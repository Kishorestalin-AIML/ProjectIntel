class UnusedFunctionDetector:
    """
    Detects functions that are never called.

    Entry points are excluded because they are
    intentionally invoked from outside the call graph.
    """

    def __init__(self, project):

        self.project = project

    def detect(self):

        self.project.unused_functions.clear()

        all_functions = set(self.project.call_graph.keys())
        all_functions.update(self.project.reverse_call_graph.keys())

        for function in sorted(all_functions):

            # Ignore entry points
            if function in self.project.entry_points:
                continue

            callers = self.project.reverse_call_graph.get(function, [])

            if len(callers) == 0:

                self.project.unused_functions.append(function)