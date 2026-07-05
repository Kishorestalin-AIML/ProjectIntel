import ast


class FunctionCallVisitor(ast.NodeVisitor):
    """
    Walks a single function/method body and extracts semantic, project-level
    calls:
      - resolves `db = Database(); db.connect()` -> "Database.connect"
      - resolves `self.foo()` / `cls.foo()` -> "CurrentClass.foo"
      - resolves `super().foo()` -> "super.foo"
      - ignores bare constructors (`Database()` is object creation, not a call)
      - ignores Python builtins (print, len, ...)
      - ignores calls rooted in an imported external module (pd.read_csv())
    """

    BUILTINS = {
        "print", "len", "dict", "list", "set", "tuple", "range",
        "enumerate", "zip", "open", "int", "str", "float", "bool",
        "sorted", "map", "filter", "isinstance", "getattr", "setattr",
        "hasattr", "type", "vars", "min", "max", "sum", "abs",
        "any", "all", "iter", "next", "repr", "format", "input",
    }

    def __init__(self, project_classes, imported_modules, current_class=None):
        self.project_classes = project_classes
        self.imported_modules = imported_modules
        self.current_class = current_class
        self.variables = {}   # local var name -> project class name
        self.calls = []

    # ------------------------------------------------------------------
    # Step 5: variable table (db = Database())
    # ------------------------------------------------------------------
    def visit_Assign(self, node):
        if len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            cls_name = self._constructed_class(node.value)
            if cls_name:
                self.variables[node.targets[0].id] = cls_name
        self.generic_visit(node)

    def _constructed_class(self, value_node):
        if isinstance(value_node, ast.Call) and isinstance(value_node.func, ast.Name):
            if value_node.func.id in self.project_classes:
                return value_node.func.id
        return None

    # ------------------------------------------------------------------
    # Step 6-11: visit calls, resolve, filter constructors
    # ------------------------------------------------------------------
    def visit_Call(self, node):
        # Step 11: bare constructor `Database()` is object creation, skip it
        if isinstance(node.func, ast.Name) and node.func.id in self.project_classes:
            self.generic_visit(node)
            return

        # Bare `super()` is a proxy object, not a call in its own right --
        # only `super().method()` (caught by _resolve below) is meaningful.
        if isinstance(node.func, ast.Name) and node.func.id == "super":
            self.generic_visit(node)
            return

        name, is_external = self._resolve(node.func)

        if name and not is_external and name.split(".")[0] not in self.BUILTINS:
            self.calls.append(name)

        # Step 14: nested calls handled automatically via recursion
        self.generic_visit(node)

    def _resolve(self, node):
        """Return (dotted_name, is_external)."""
        # foo()
        if isinstance(node, ast.Name):
            return node.id, node.id in self.imported_modules

        # obj.foo() / self.foo() / cls.foo() / super().foo() / module.foo()
        if isinstance(node, ast.Attribute):
            base = node.value

            # Step 8: self.method() -> CurrentClass.method
            if isinstance(base, ast.Name) and base.id == "self" and self.current_class:
                return f"{self.current_class}.{node.attr}", False

            # Step 9: cls.method() -> CurrentClass.method
            if isinstance(base, ast.Name) and base.id == "cls" and self.current_class:
                return f"{self.current_class}.{node.attr}", False

            # Step 10: super().method() -> super.method
            if isinstance(base, ast.Call) and isinstance(base.func, ast.Name) and base.func.id == "super":
                return f"super.{node.attr}", False

            # Database().connect() -> Database.connect (chained construction)
            if isinstance(base, ast.Call) and isinstance(base.func, ast.Name) and base.func.id in self.project_classes:
                return f"{base.func.id}.{node.attr}", False

            # Step 6: var.method() -> ResolvedClass.method
            if isinstance(base, ast.Name) and base.id in self.variables:
                return f"{self.variables[base.id]}.{node.attr}", False

            # Step 13: pd.read_csv() -> external, mark for filtering
            if isinstance(base, ast.Name) and base.id in self.imported_modules:
                return f"{base.id}.{node.attr}", True

            root_name, root_external = self._resolve(base)
            if root_name:
                return f"{root_name}.{node.attr}", root_external
            return node.attr, True  # unresolvable root: treat conservatively as external

        return None, False


class CallExtractor:
    """
    Extracts a project-level call map from a single Python source file.

    Returns
    -------
    dict
        {
            "Auth.login": ["Database.close", "Database.connect", "hash_password"],
            "helper": [...],
        }
    """

    @staticmethod
    def extract(file_path, project_classes=None):
        """
        Parameters
        ----------
        file_path : str
        project_classes : set[str], optional
            Every class name known across the WHOLE project (not just this
            file). In a multi-file project, `Database` may be defined in
            database.py but instantiated in auth.py -- resolving
            `db.connect()` to `Database.connect` requires knowing about
            `Database` even though it isn't defined in auth.py. An earlier,
            project-wide "discover classes" pass should build this set once
            and pass it in to every file's extract() call.
            If omitted, falls back to classes discovered in this file only
            (useful for standalone/single-file testing).
        """
        with open(file_path, "r", encoding="utf-8") as f:
            source = f.read()

        tree = ast.parse(source)

        local_classes = CallExtractor._collect_classes(tree)
        all_classes = set(project_classes) if project_classes is not None else set()
        # Classes defined in *this* file are always included even if the
        # caller passed a project-wide set that predates this file.
        all_classes |= local_classes

        imported_modules = CallExtractor._collect_imports(tree)

        call_map = {}
        CallExtractor._walk(tree.body, all_classes, imported_modules, call_map, current_class=None)
        return call_map

    # Step 2: collect every class defined in the file
    @staticmethod
    def _collect_classes(tree):
        return {node.name for node in ast.walk(tree) if isinstance(node, ast.ClassDef)}

    # Track `import x as y` aliases so we can flag `y.foo()` as external.
    # `from x import y` is intentionally NOT tracked here -- per the spec,
    # names like `hash_password` pulled in via `from utils import hash_password`
    # are treated as project-level callables, not external calls.
    @staticmethod
    def _collect_imports(tree):
        modules = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    modules.add(alias.asname or alias.name.split(".")[0])
        return modules

    # Step 3-4: walk top-level functions and classes, visiting each
    # function/method body with the correct current_class context.
    @staticmethod
    def _walk(body, project_classes, imported_modules, call_map, current_class):
        for node in body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                visitor = FunctionCallVisitor(project_classes, imported_modules, current_class)
                visitor.visit(node)
                key = f"{current_class}.{node.name}" if current_class else node.name
                call_map[key] = sorted(set(visitor.calls))

            elif isinstance(node, ast.ClassDef):
                CallExtractor._walk(node.body, project_classes, imported_modules, call_map, current_class=node.name)