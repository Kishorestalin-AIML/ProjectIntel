from pathlib import Path


class PathUtils:
    """
    Utility methods for working with file paths.
    """

    @staticmethod
    def get_module_name(file_path):
        """
        Convert a file path into a module name.

        Example:
            sample_repo/auth.py -> auth
            app/users.py -> users
        """
        return Path(file_path).stem

    @staticmethod
    def is_python_file(file_path):
        """
        Check whether the file is a Python file.
        """
        return Path(file_path).suffix == ".py"

    @staticmethod
    def normalize(file_path):
        """
        Normalize a file path.

        Example:
            sample_repo\\auth.py
            ->
            sample_repo/auth.py
        """
        return str(Path(file_path))

    @staticmethod
    def file_name(file_path):
        """
        Get only the file name.

        Example:
            sample_repo/auth.py
            ->
            auth.py
        """
        return Path(file_path).name

    @staticmethod
    def file_stem(file_path):
        """
        Get the file name without extension.

        Example:
            sample_repo/auth.py
            ->
            auth
        """
        return Path(file_path).stem

    @staticmethod
    def parent_directory(file_path):
        """
        Get the parent directory.

        Example:
            sample_repo/auth.py
            ->
            sample_repo
        """
        return str(Path(file_path).parent)

    @staticmethod
    def exists(file_path):
        """
        Check whether the path exists.
        """
        return Path(file_path).exists()