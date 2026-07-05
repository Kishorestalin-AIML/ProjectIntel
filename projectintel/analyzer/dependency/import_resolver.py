from pathlib import Path

from projectintel.models.metadata import ProjectMetadata


class ImportResolver:
    """
    Resolves extracted imports into:

    1. Local project dependencies
    2. External libraries
    """

    def __init__(self, metadata: ProjectMetadata):

        self.metadata = metadata
        self.module_map = self._build_module_map()

    def _build_module_map(self):
        """
        Build a lookup table.

        Example:

        auth     -> sample_repo/auth.py
        database -> sample_repo/database.py
        users    -> sample_repo/users.py
        """

        module_map = {}

        for file in self.metadata.files:

            module_name = Path(file.path).stem

            module_map[module_name] = file.path

        return module_map

    def resolve(self, imports):
        """
        Resolve a list of imports.

        Returns:

        (
            dependencies,
            external_imports
        )
        """

        dependencies = []
        external_imports = []

        for module in imports:

            # Handle dotted imports
            #
            # sklearn.model_selection
            # package.utils.helper
            #
            # Only compare the root module.

            root_module = module.split(".")[0]

            if root_module in self.module_map:

                dependencies.append(
                    self.module_map[root_module]
                )

            else:

                external_imports.append(module)

        return (
            sorted(set(dependencies)),
            sorted(set(external_imports))
        )