from projectintel.models.metadata import ProjectMetadata


class ReverseDependency:
    """
    Builds the reverse dependency graph.

    Example:

    Dependency Graph

    main.py
        ├── auth.py
        └── database.py

    Reverse Graph

    auth.py
        ← main.py

    database.py
        ← main.py
    """

    def __init__(self, metadata: ProjectMetadata):

        self.metadata = metadata

    def build(self):
        """
        Build reverse dependency graph.
        """

        reverse_graph = {}

        # Initialize every file
        for file in self.metadata.files:
            reverse_graph[file.path] = []

        # Reverse the edges
        for source, targets in self.metadata.dependency_graph.items():

            for target in targets:

                reverse_graph.setdefault(target, [])

                reverse_graph[target].append(source)

        self.metadata.reverse_dependencies = reverse_graph

        return reverse_graph