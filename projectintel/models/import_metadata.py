from dataclasses import dataclass


@dataclass
class ImportMetadata:
    """
    Represents a single import statement.
    """

    module: str

    imported_name: str

    alias: str | None = None

    is_local: bool = False

    resolved_path: str | None = None