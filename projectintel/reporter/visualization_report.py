class VisualizationReport:
    """
    Prints information about generated visualizations.
    """

    def __init__(self, project):
        self.project = project

    def print(self):

        print("\n========== PHASE 4 ==========\n")

        if self.project.dependency_graph_image:
            print("Dependency Graph")
            print(self.project.dependency_graph_image)
            print()

        if self.project.call_graph_image:
            print("Call Graph")
            print(self.project.call_graph_image)
            print()

        if self.project.execution_flow_image:
            print("Execution Flow")
            print(self.project.execution_flow_image)
            print()

        if self.project.dashboard_file:
            print("Dashboard")
            print(self.project.dashboard_file)
            print()

        if self.project.html_report:
            print("HTML Report")
            print(self.project.html_report)
            print()