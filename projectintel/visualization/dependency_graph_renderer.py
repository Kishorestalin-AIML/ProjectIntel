import networkx as nx


class DependencyGraphRenderer:
    """
    Builds a NetworkX dependency graph from the project metadata.

    Responsibility
    --------------
    - Read project.dependency_graph
    - Create graph nodes
    - Create graph edges
    - Return the graph object

    This class DOES NOT render or save images.
    """

    def __init__(self, project):
        self.project = project
        self.graph = nx.DiGraph()

    def build(self):
        """
        Build and return the dependency graph.
        """

        dependency_graph = self.project.dependency_graph

        for source, targets in dependency_graph.items():

            # Add source node
            self.graph.add_node(source)

            # Add dependency edges
            for target in targets:
                self.graph.add_node(target)
                self.graph.add_edge(source, target)

        return self.graph