from pathlib import Path


class FileScanner:
    """
    Recursively scans a repository and returns all Python source files.

    Responsibilities:
    - Traverse the project directory.
    - Ignore non-source directories.
    - Return a sorted list of Python files.

    This class performs NO parsing or analysis.
    """

    IGNORE_DIRS = {
        "__pycache__",
        ".git",
        ".github",
        ".idea",
        ".vscode",
        ".venv",
        "venv",
        "env",
        "build",
        "dist",
        ".pytest_cache",
        ".mypy_cache",
        ".tox",
        ".eggs",
        "site-packages",
        "node_modules",
    }

    PYTHON_EXTENSION = ".py"

    @classmethod
    def scan(cls, root_path):
        """
        Scan a repository for Python files.

        Parameters
        ----------
        root_path : str | Path
            Root directory of the project.

        Returns
        -------
        list[Path]
            Sorted list of Python source files.
        """

        root = Path(root_path).resolve()

        if not root.exists():
            raise FileNotFoundError(f"Directory does not exist: {root}")

        if not root.is_dir():
            raise NotADirectoryError(f"{root} is not a directory.")

        python_files = []

        for file in root.rglob(f"*{cls.PYTHON_EXTENSION}"):

            if any(part in cls.IGNORE_DIRS for part in file.parts):
                continue

            python_files.append(file)

        return sorted(python_files)