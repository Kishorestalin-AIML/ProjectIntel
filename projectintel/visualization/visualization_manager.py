from projectintel.visualization.dependency_graph_renderer import (
    DependencyGraphRenderer,
)
from projectintel.visualization.call_graph_renderer import (
    CallGraphRenderer,
)
from projectintel.visualization.execution_flow_renderer import (
    ExecutionFlowRenderer,
)
from projectintel.visualization.graph_exporter import (
    GraphExporter,
)
from projectintel.visualization.dashboard_generator import DashboardGenerator

from projectintel.visualization.html_report import HTMLReport
"""
class VisualizationManager:
   

    def __init__(self, project):

        self.project = project

        self.exporter = GraphExporter()

    def generate(self):
    

        # ----------------------------
        # Dependency Graph
        # ----------------------------

        dependency_graph = (
            DependencyGraphRenderer(self.project)
            .build()
        )

        self.project.dependency_graph_image = (
            self.exporter.export(
                dependency_graph,
                "dependency_graph.png",
                "Dependency Graph",
            )
        )

        # ----------------------------
        # Call Graph
        # ----------------------------

        call_graph = (
            CallGraphRenderer(self.project)
            .build()
        )

        self.project.call_graph_image = (
            self.exporter.export(
                call_graph,
                "call_graph.png",
                "Function Call Graph",
            )
        )

        # ----------------------------
        # Execution Flow
        # ----------------------------

        execution_graph = (
            ExecutionFlowRenderer(self.project)
            .build()
        )

        self.project.execution_flow_image = (
            self.exporter.export(
                execution_graph,
                "execution_flow.png",
                "Execution Flow",
            )
        )
        
        self.project.dashboard_file = DashboardGenerator(
            self.project
        ).generate()

        self.project.dashboard_file = HTMLReport(
            self.project
        ).generate()

        """

class VisualizationManager:

    def __init__(self, project):
        self.project = project
        self.exporter = GraphExporter()

    def generate(self):

        dependency_graph = DependencyGraphRenderer(
            self.project
        ).build()

        self.project.dependency_graph_image = self.exporter.export(
            dependency_graph,
            "dependency_graph.png",
            "Dependency Graph",
        )

        call_graph = CallGraphRenderer(
            self.project
        ).build()

        self.project.call_graph_image = self.exporter.export(
            call_graph,
            "call_graph.png",
            "Function Call Graph",
        )

        execution_graph = ExecutionFlowRenderer(
            self.project
        ).build()

        self.project.execution_flow_image = self.exporter.export(
            execution_graph,
            "execution_flow.png",
            "Execution Flow",
        )

        self.project.html_report = HTMLReport(
            self.project
        ).generate()