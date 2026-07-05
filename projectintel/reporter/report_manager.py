from projectintel.reporter.summary_report import SummaryReport
from projectintel.reporter.dependency_report import DependencyReport
from projectintel.reporter.semantic_report import SemanticReport
from projectintel.reporter.visualization_report import VisualizationReport

class ReportManager:
    """
    Runs every available report.
    """

    def __init__(self, project):
        self.project = project

    def print_all(self):

        SummaryReport(self.project).print()

        DependencyReport(self.project).print()

        SemanticReport(self.project).print()
        
        VisualizationReport(self.project).print()