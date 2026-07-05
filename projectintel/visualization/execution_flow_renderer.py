import networkx as nx


class ExecutionFlowRenderer:
    """
    Builds a NetworkX execution flow graph.

    Responsibility
    --------------
    - Read project.execution_flow
    - Read project.entry_points
    - Create nodes and edges
    - Return a NetworkX DiGraph

    This class DOES NOT save or display the graph.
    """

    def __init__(self, project):

        self.project = project
        self.graph = nx.DiGraph()

    def build(self):
        """
        Build the execution flow graph.
        """

        execution_flow = self.project.execution_flow

        for entry_point in self.project.entry_points:

            self.graph.add_node(entry_point)

            visited = set()

            self._build_flow(entry_point, execution_flow, visited)

        return self.graph

    def _build_flow(self, function_name, execution_flow, visited):
        """
        Recursively build execution flow.
        """

        if function_name in visited:
            return

        visited.add(function_name)

        for called_function in execution_flow.get(function_name, []):

            self.graph.add_node(called_function)

            self.graph.add_edge(function_name, called_function)

            self._build_flow(
                called_function,
                execution_flow,
                visited,
            )