class ExecutionFlow:
    """
    Builds the execution flow starting from each entry point.

    Example
    -------

    Entry Point:
        main

    Call Graph:

        main
            ├── Auth.login
            └── verify_password

        Auth.login
            ├── Database.connect
            ├── get_user
            └── hash_password

    Execution Flow:

        {
            "main": [
                "main",
                "Auth.login",
                "Database.connect",
                "get_user",
                "hash_password",
                "generate_token",
                "Database.close",
                "verify_password"
            ]
        }
    """

    def __init__(self, project):

        self.project = project

    def build(self):

        self.project.execution_flow.clear()

        for entry in self.project.entry_points:

            visited = set()

            flow = []

            self._dfs(entry, visited, flow)

            self.project.execution_flow[entry] = flow

    def _dfs(self, function, visited, flow):

        if function in visited:
            return

        visited.add(function)

        flow.append(function)

        for callee in self.project.call_graph.get(function, []):

            self._dfs(callee, visited, flow)