import ast

from projectintel.models.metadata import FileMetadata


class PythonScanner:
    """
    Parses a Python file and extracts structural metadata.

    Phase 1
    --------
    - Functions
    - Classes

    Phase 2
    --------
    - Imports
    - External Imports

    Phase 3
    --------
    - Ready for Call Graph Extraction
    """

    @staticmethod
    def scan_file(file_path):
        """
        Scan a single Python file and return its metadata.
        """

        with open(file_path, "r", encoding="utf-8") as f:
            source = f.read()

        tree = ast.parse(source)

        metadata = FileMetadata(path=str(file_path))

        for node in tree.body:

            # =====================================
            # Imports
            # =====================================

            if isinstance(node, ast.Import):

                for alias in node.names:
                    metadata.imports.append(alias.name)
                    metadata.external_imports.append(alias.name)

            elif isinstance(node, ast.ImportFrom):

                module = node.module or ""

                metadata.imports.append(module)

                # Relative imports are probably local
                if node.level > 0:
                    metadata.dependencies.append(module)
                else:
                    metadata.external_imports.append(module)

            # =====================================
            # Functions
            # =====================================

            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):

                metadata.functions.append(node.name)

            # =====================================
            # Classes
            # =====================================

            elif isinstance(node, ast.ClassDef):

                metadata.classes.append(node.name)

                for item in node.body:

                    if isinstance(
                        item,
                        (
                            ast.FunctionDef,
                            ast.AsyncFunctionDef,
                        ),
                    ):

                        metadata.functions.append(
                            f"{node.name}.{item.name}"
                        )

        # -----------------------------------------
        # Remove duplicates while preserving order
        # -----------------------------------------

        metadata.functions = list(dict.fromkeys(metadata.functions))
        metadata.classes = list(dict.fromkeys(metadata.classes))
        metadata.imports = list(dict.fromkeys(metadata.imports))
        metadata.dependencies = list(dict.fromkeys(metadata.dependencies))
        metadata.external_imports = list(
            dict.fromkeys(metadata.external_imports)
        )

        return metadata