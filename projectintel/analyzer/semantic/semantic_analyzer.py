from projectintel.analyzer.semantic.call_graph_builder import CallGraphBuilder
from projectintel.analyzer.semantic.reverse_call_graph import ReverseCallGraph
from projectintel.analyzer.semantic.entry_point_detector import EntryPointDetector
from projectintel.analyzer.semantic.execution_flow import ExecutionFlow
from projectintel.analyzer.semantic.critical_function_analyzer import (
    CriticalFunctionAnalyzer,
)
from projectintel.analyzer.semantic.unused_function_detector import (
    UnusedFunctionDetector,
)


class SemanticAnalyzer:
    """
    Executes the complete Phase 3 semantic analysis pipeline.
    """

    def __init__(self, project):

        self.project = project

    def analyze(self):

        # ------------------------------------
        # Build call graph
        # ------------------------------------

        CallGraphBuilder(self.project).build()

        # ------------------------------------
        # Reverse call graph
        # ------------------------------------

        ReverseCallGraph(self.project).build()

        # ------------------------------------
        # Detect entry points
        # ------------------------------------

        EntryPointDetector(self.project).detect()

        # ------------------------------------
        # Build execution flow
        # ------------------------------------

        ExecutionFlow(self.project).build()

        # ------------------------------------
        # Analyze critical functions
        # ------------------------------------

        CriticalFunctionAnalyzer(self.project).analyze()

        # ------------------------------------
        # Detect unused functions
        # ------------------------------------

        UnusedFunctionDetector(self.project).detect()