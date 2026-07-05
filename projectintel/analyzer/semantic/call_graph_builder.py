from projectintel.analyzer.semantic.call_extractor import CallExtractor


class CallGraphBuilder:
    """
    Builds the project-wide function call graph.

    Example
    -------
    {
        "main": [
            "Auth.login",
            "verify_password"
        ],

        "Auth.login": [
            "Database.connect",
            "get_user",
            "hash_password",
            "generate_token",
            "Database.close"
        ]
    }
    """

    def __init__(self, project):

        self.project = project

    def build(self):
        """
        Build the complete project call graph.
        """

        self.project.call_graph.clear()

        for file in self.project.files:

            file_graph = CallExtractor.extract(file.path)

            # Store per-file graph
            file.call_graph = file_graph

            # Merge into project graph
            for function, calls in file_graph.items():

                if function not in self.project.call_graph:

                    self.project.call_graph[function] = []

                self.project.call_graph[function].extend(calls)

        # ----------------------------------------
        # Remove duplicate calls
        # ----------------------------------------

        for function in self.project.call_graph:

            self.project.call_graph[function] = sorted(
                set(self.project.call_graph[function])
            )