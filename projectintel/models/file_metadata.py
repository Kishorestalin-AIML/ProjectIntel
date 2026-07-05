from dataclasses import dataclass, field
from typing import List

from projectintel.models.function_metadata import FunctionMetadata
from projectintel.models.class_metadata import ClassMetadata
from projectintel.models.import_metadata import ImportMetadata


@dataclass
class FileMetadata:
    """
    Stores metadata for a Python source file.
    """

    path: str

    module_name: str

    imports: List[ImportMetadata] = field(default_factory=list)

    classes: List[ClassMetadata] = field(default_factory=list)

    functions: List[FunctionMetadata] = field(default_factory=list)

    global_variables: List[str] = field(default_factory=list)

    docstring: str | None = None