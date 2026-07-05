import ast


class ImportExtractor:
    """
    Extracts import statements from a Python file.

    Example:

    import os
    import pandas

    from auth import login

    Returns:

    [
        "os",
        "pandas",
        "auth"
    ]
    """

    @staticmethod
    def extract(file_path):

        with open(file_path, "r", encoding="utf-8") as file:
            tree = ast.parse(file.read())

        imports = []

        for node in ast.walk(tree):

            # import os
            # import numpy as np

            if isinstance(node, ast.Import):

                for alias in node.names:
                    imports.append(alias.name)

            # from auth import login

            elif isinstance(node, ast.ImportFrom):

                if node.module:
                    imports.append(node.module)

        return sorted(set(imports))