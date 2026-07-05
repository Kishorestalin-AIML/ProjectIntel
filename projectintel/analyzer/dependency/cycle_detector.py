from projectintel.models.metadata import ProjectMetadata


class CycleDetector:
    """
    Detects circular dependencies in the dependency graph.

    Example:

    A.py -> B.py
    B.py -> C.py
    C.py -> A.py
    """

    def __init__(self, metadata: ProjectMetadata):

        self.metadata = metadata

    def detect(self):
        """
        Detect all dependency cycles.
        """

        graph = self.metadata.dependency_graph

        visited = set()
        cycles = []

        for node in graph:

            if node not in visited:
                self._dfs(
                    node=node,
                    graph=graph,
                    visited=visited,
                    stack=[],
                    cycles=cycles
                )

        self.metadata.cycles = cycles

        return cycles

    def _dfs(self, node, graph, visited, stack, cycles):

        visited.add(node)
        stack.append(node)

        for neighbour in graph.get(node, []):

            if neighbour not in visited:

                self._dfs(
                    neighbour,
                    graph,
                    visited,
                    stack,
                    cycles
                )

            elif neighbour in stack:

                start = stack.index(neighbour)

                cycle = stack[start:] + [neighbour]

                if cycle not in cycles:
                    cycles.append(cycle)

        stack.pop()