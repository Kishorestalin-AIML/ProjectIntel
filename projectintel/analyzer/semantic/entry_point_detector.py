import ast


class EntryPointDetector:
    """
    Detects project entry points.

    Currently detects:

        if __name__ == "__main__":
            main()

    Future versions can detect:

    - FastAPI
    - Flask
    - Django
    - Typer
    - Click
    - Celery
    """

    def __init__(self, project):

        self.project = project

    def detect(self):

        self.project.entry_points.clear()

        for file in self.project.files:

            with open(file.path, "r", encoding="utf-8") as f:

                tree = ast.parse(f.read())

            for node in ast.walk(tree):

                if not isinstance(node, ast.If):
                    continue

                if self._is_main_check(node):

                    for stmt in node.body:

                        if isinstance(stmt, ast.Expr):

                            if isinstance(stmt.value, ast.Call):

                                func = stmt.value.func

                                if isinstance(func, ast.Name):

                                    self.project.entry_points.append(func.id)

        self.project.entry_points = sorted(
            set(self.project.entry_points)
        )

    @staticmethod
    def _is_main_check(node):

        test = node.test

        if not isinstance(test, ast.Compare):
            return False

        if not isinstance(test.left, ast.Name):
            return False

        if test.left.id != "__name__":
            return False

        if not test.comparators:
            return False

        comparator = test.comparators[0]

        if not isinstance(comparator, ast.Constant):
            return False

        return comparator.value == "__main__"