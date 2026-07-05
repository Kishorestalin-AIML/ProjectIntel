class CriticalFunctionAnalyzer:
    """
    Finds the most important functions in the project.

    Score =
        incoming calls + outgoing calls
    """

    def __init__(self, project):

        self.project = project

    def analyze(self):

        self.project.critical_functions.clear()

        scores = {}

        all_functions = set(self.project.call_graph.keys())
        all_functions.update(self.project.reverse_call_graph.keys())

        for function in all_functions:

            incoming = len(
                self.project.reverse_call_graph.get(function, [])
            )

            outgoing = len(
                self.project.call_graph.get(function, [])
            )

            score = incoming + outgoing

            scores[function] = score

        # Sort by highest score first
        ranked = sorted(
            scores.items(),
            key=lambda item: (-item[1], item[0])
        )

        self.project.critical_functions = ranked