from dataclasses import dataclass


@dataclass
class ProjectStatistics:

    total_files: int = 0

    total_python_files: int = 0

    total_classes: int = 0

    total_functions: int = 0

    total_lines: int = 0