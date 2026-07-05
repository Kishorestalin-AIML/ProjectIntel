from projectintel.analyzer.dependency.import_extractor import ImportExtractor
from projectintel.analyzer.dependency.import_resolver import ImportResolver
from projectintel.models.metadata import ProjectMetadata


class DependencyBuilder:

    def __init__(self, metadata: ProjectMetadata):

        self.metadata = metadata
        self.resolver = ImportResolver(metadata)

    def build(self):

        dependency_graph = {}

        for file in self.metadata.files:

            imports = ImportExtractor.extract(file.path)

            file.imports = imports

            dependencies, external = self.resolver.resolve(imports)

            file.dependencies = dependencies
            file.external_imports = external

            dependency_graph[file.path] = dependencies

        self.metadata.dependency_graph = dependency_graph

        return dependency_graph