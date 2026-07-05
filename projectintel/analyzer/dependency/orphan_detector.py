from projectintel.models.metadata import ProjectMetadata


class OrphanDetector:
    """
    Detects orphan (isolated) files.

    An orphan file is a file that is not imported
    by any other file in the project.
    """

    def __init__(self, metadata: ProjectMetadata):

        self.metadata = metadata

    def detect(self):
        """
        Detect orphan files.
        """

        orphan_files = []

        reverse_graph = self.metadata.reverse_dependencies

        for file in self.metadata.files:

            users = reverse_graph.get(file.path, [])

            if len(users) == 0:
                orphan_files.append(file.path)

        self.metadata.orphan_files = orphan_files

        return orphan_files