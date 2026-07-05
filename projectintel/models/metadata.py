"""from dataclasses import dataclass, field


@dataclass
class FileMetadata:


    path: str

    # Phase 1
    functions: list[str] = field(default_factory=list)
    classes: list[str] = field(default_factory=list)

    # Phase 2
    imports: list[str] = field(default_factory=list)
    dependencies: list[str] = field(default_factory=list)
    external_imports: list[str] = field(default_factory=list)


@dataclass
class ProjectMetadata:

    root_path: str

    files: list[FileMetadata] = field(default_factory=list)

    # Phase 2
    dependency_graph: dict[str, list[str]] = field(default_factory=dict)
    reverse_dependencies: dict[str, list[str]] = field(default_factory=dict)
    orphan_files: list[str] = field(default_factory=list)
    cycles: list[list[str]] = field(default_factory=list)

    @property
    def total_files(self):
        return len(self.files)

    @property
    def total_functions(self):
        return sum(len(file.functions) for file in self.files)

    @property
    def total_classes(self):
        return sum(len(file.classes) for file in self.files)
    
"""

from dataclasses import dataclass, field


@dataclass
class FileMetadata:
    """
    Metadata for a single Python file.
    """

    path: str

    # ==========================
    # Phase 1
    # ==========================

    functions: list[str] = field(default_factory=list)
    classes: list[str] = field(default_factory=list)

    # ==========================
    # Phase 2
    # ==========================

    imports: list[str] = field(default_factory=list)
    dependencies: list[str] = field(default_factory=list)
    external_imports: list[str] = field(default_factory=list)

    # ==========================
    # Phase 3
    # ==========================

    # Function -> Called Functions
    call_graph: dict[str, list[str]] = field(default_factory=dict)

    # Function -> Callers
    reverse_call_graph: dict[str, list[str]] = field(default_factory=dict)

    # Execution flow starting from entry points
    execution_flow: dict[str, list[str]] = field(default_factory=dict)

    # Entry point functions inside this file
    entry_points: list[str] = field(default_factory=list)

    # Functions that are never called
    unused_functions: list[str] = field(default_factory=list)

    # Frequently used / important functions
    critical_functions: list[tuple[str, int]] = field(default_factory=list)

    ##=========PHASE 4=====================#

    dependency_graph_image: str = ""

    call_graph_image: str = ""

    execution_flow_image: str =""

    dashboard_file: str = ""

    html_report: str = ""

@dataclass
class ProjectMetadata:
    """
    Metadata for the complete project.
    """

    root_path: str

    files: list[FileMetadata] = field(default_factory=list)

    # ==========================
    # Phase 2
    # ==========================

    dependency_graph: dict[str, list[str]] = field(default_factory=dict)

    reverse_dependencies: dict[str, list[str]] = field(default_factory=dict)

    orphan_files: list[str] = field(default_factory=list)

    cycles: list[list[str]] = field(default_factory=list)

    # ==========================
    # Phase 3
    # ==========================

    # Complete project call graph
    call_graph: dict[str, list[str]] = field(default_factory=dict)

    # Reverse function call graph
    reverse_call_graph: dict[str, list[str]] = field(default_factory=dict)

    # Project execution graph
    execution_flow: dict[str, list[str]] = field(default_factory=dict)

    # All detected entry points
    entry_points: list[str] = field(default_factory=list)

    # High importance functions
    critical_functions: list[tuple[str, int]] = field(default_factory=list)

    # Dead / unused functions
    unused_functions: list[str] = field(default_factory=list)

    ##===========PHASE 4 ================#
    #====================================#

    dependency_graph_image: str = ""

    call_graph_image: str = ""

    execution_flow_image: str =""

    dashboard_file: str = ""

    html_report: str = ""

    @property
    def total_files(self):
        return len(self.files)

    @property
    def total_functions(self):
        return sum(len(file.functions) for file in self.files)

    @property
    def total_classes(self):
        return sum(len(file.classes) for file in self.files)