class ReverseCallGraph:
    """
    Builds the reverse function call graph.

    Example
    -------

    Call Graph

    {
        "main": [
            "Auth.login",
            "verify_password"
        ],

        "verify_password": [
            "hash_password"
        ]
    }

    Reverse Call Graph

    {
        "Auth.login": [
            "main"
        ],

        "verify_password": [
            "main",
            "async_login"
        ],

        "hash_password": [
            "verify_password",
            "Auth.login"
        ]
    }
    """

    def __init__(self, project):

        self.project = project

    def build(self):
        """
        Build the reverse call graph.
        """

        self.project.reverse_call_graph.clear()

        # --------------------------------------------------
        # Ensure every discovered function exists as a key
        # --------------------------------------------------

        for function in self.project.call_graph:

            self.project.reverse_call_graph.setdefault(function, [])

        # --------------------------------------------------
        # Reverse the graph
        # --------------------------------------------------

        for caller, callees in self.project.call_graph.items():

            for callee in callees:

                self.project.reverse_call_graph.setdefault(callee, [])

                self.project.reverse_call_graph[callee].append(caller)

        # --------------------------------------------------
        # Remove duplicates
        # --------------------------------------------------

        for function in self.project.reverse_call_graph:

            self.project.reverse_call_graph[function] = sorted(
                set(self.project.reverse_call_graph[function])
            )