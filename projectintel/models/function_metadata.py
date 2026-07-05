from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class FunctionMetadata:
    """
    Stores metadata about a Python function or method.
    """

    name: str
    qualified_name: str
    module: str

    class_name: Optional[str] = None

    arguments: List[str] = field(default_factory=list)

    return_annotation: Optional[str] = None

    decorators: List[str] = field(default_factory=list)

    docstring: Optional[str] = None

    line_number: int = 0

    end_line: int = 0

    is_async: bool = False

    # Phase 3
    calls: List[str] = field(default_factory=list)

    called_by: List[str] = field(default_factory=list)