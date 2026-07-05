from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class ClassMetadata:
    """
    Stores metadata about a Python class.
    """

    name: str

    module: str

    qualified_name: str

    base_classes: List[str] = field(default_factory=list)

    decorators: List[str] = field(default_factory=list)

    methods: List[str] = field(default_factory=list)

    docstring: Optional[str] = None

    line_number: int = 0

    end_line: int = 0