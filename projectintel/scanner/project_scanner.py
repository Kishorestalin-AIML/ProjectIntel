from pathlib import Path

from projectintel.models.metadata import ProjectMetadata
from projectintel.scanner.file_scanner import FileScanner
from projectintel.scanner.python_scanner import PythonScanner


class ProjectScanner:
    """
    Coordinates the complete repository scan.

    Phase 1:
        - Discover Python files
        - Parse each file
        - Build ProjectMetadata

    Future Phases:
        - Dependency Analysis
        - Semantic Analysis
        - Quality Analysis
        - Documentation
    """

    def __init__(self, root_path):

        self.root_path = Path(root_path).resolve()

    def scan_project(self):
        """
        Scan the repository and build ProjectMetadata.

        Returns
        -------
        ProjectMetadata
        """

        project = ProjectMetadata(root_path=str(self.root_path))

        python_files = self._discover_files()

        for file_path in python_files:

            file_metadata = PythonScanner.scan_file(file_path)

            project.files.append(file_metadata)

        return project

    # ---------------------------------------------------------
    # Private Helpers
    # ---------------------------------------------------------

    def _discover_files(self):
        """
        Discover all Python source files.
        """

        return FileScanner.scan(self.root_path)