import networkx as nx


class CallGraphRenderer:
    """
    Builds a NetworkX function call graph.

    Responsibility
    --------------
    - Read project.call_graph
    - Create nodes for every function
    - Create edges for every function call
    - Return a NetworkX DiGraph

    This class DOES NOT save or display the graph.
    """

    def __init__(self, project):

        self.project = project
        self.graph = nx.DiGraph()

    def build(self):
        """
        Build the function call graph.
        """

        call_graph = self.project.call_graph

        for caller, callees in call_graph.items():

            # Add caller node
            self.graph.add_node(caller)

            # Add called functions
            for callee in callees:

                self.graph.add_node(callee)

                self.graph.add_edge(caller, callee)

        return self.graph