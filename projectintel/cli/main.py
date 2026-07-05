import sys

from projectintel.scanner.project_scanner import ProjectScanner

# ----------------------------
# Phase 2
# ----------------------------
from projectintel.analyzer.dependency.dependency_builder import DependencyBuilder
from projectintel.analyzer.dependency.reverse_dependency import ReverseDependency
from projectintel.analyzer.dependency.cycle_detector import CycleDetector
from projectintel.analyzer.dependency.orphan_detector import OrphanDetector
from projectintel.reporter import ReportManager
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
from projectintel.analyzer.semantic import SemanticAnalyzer
from projectintel.visualization.dependency_graph_renderer import (
    DependencyGraphRenderer,
)
from projectintel.visualization.call_graph_renderer import (
    CallGraphRenderer,
)

from projectintel.visualization.execution_flow_renderer import (
    ExecutionFlowRenderer,
)
from projectintel.visualization.graph_exporter import GraphExporter
from projectintel.visualization.visualization_manager import (
    VisualizationManager,
)
# ----------------------------
# Phase 3 (Future)
# ----------------------------
# from projectintel.analyzer.semantic.semantic_analyzer import SemanticAnalyzer


class ProjectIntelCLI:
    """
    Command Line Interface for ProjectIntel.
    """

    @staticmethod
    def analyze(project_path):
        """
        Run the complete analysis pipeline.
        """

        # ----------------------------
        # Phase 1
        # ----------------------------

        scanner = ProjectScanner(project_path)
        project = scanner.scan_project()

        # ----------------------------
        # Phase 2
        # ----------------------------

        DependencyBuilder(project).build()
        ReverseDependency(project).build()
        CycleDetector(project).detect()
        OrphanDetector(project).detect()

        # ----------------------------
        # Phase 3 (Future)
        # ----------------------------

        ReverseCallGraph(project).build()
        CallGraphBuilder(project).build()
        EntryPointDetector(project).detect()
        ExecutionFlow(project).build()
        CriticalFunctionAnalyzer(project).analyze()
        UnusedFunctionDetector(project).detect()
    

        dependency_graph = DependencyGraphRenderer(project).build()
        call_graph = CallGraphRenderer(project).build()
        execution_graph = ExecutionFlowRenderer(project).build()
        exporter = GraphExporter()
        VisualizationManager(project).generate()

        project.dependency_graph_image = exporter.export(
            dependency_graph,
            "dependency_graph.png",
            "Dependency Graph",
        )

        project.call_graph_image = exporter.export(
            call_graph,
            "call_graph.png",
            "Function Call Graph",
            )

        project.execution_flow_image = exporter.export(
                execution_graph,
            "execution_flow.png",
            "Execution Flow",
            )
        
        return project


def print_summary(project):

    print("\n========== PROJECT SUMMARY ==========\n")

    print(f"Project : {project.root_path}")
    print(f"Files : {project.total_files}")
    print(f"Classes : {project.total_classes}")
    print(f"Functions : {project.total_functions}")

    print("\n------------- FILES -------------\n")

    for file in project.files:

        print(file.path)

        print("  Classes:")

        if file.classes:
            for cls in file.classes:
                print(f"    - {cls}")
        else:
            print("    None")

        print("  Functions:")

        if file.functions:
            for func in file.functions:
                print(f"    - {func}")
        else:
            print("    None")

        print()

    print("\n========== PHASE 2 ==========\n")

    print("Dependency Graph:")

    for source, targets in project.dependency_graph.items():

        print(source)

        if targets:
            for target in targets:
                print(f"   -> {target}")
        else:
            print("   No Dependencies")

    print("\nReverse Dependencies:")

    for target, users in project.reverse_dependencies.items():

        print(target)

        if users:
            for user in users:
                print(f"   <- {user}")
        else:
            print("   No Reverse Dependencies")

    print("\nCycles:")

    if project.cycles:

        for cycle in project.cycles:
            print(" -> ".join(cycle))

    else:
        print("No Cycles")

    print("\nOrphan Files:")

    if project.orphan_files:

        for file in project.orphan_files:
            print(file)

    else:
        print("No Orphan Files")

    # ----------------------------
    # Phase 3
    # ----------------------------

    print("\n========== PHASE 3 ==========\n")

    print(f"Entry Points: {len(project.entry_points)}")
    print(f"Critical Functions: {len(project.critical_functions)}")
    print(f"Unused Functions: {len(project.unused_functions)}")


def main():

    if len(sys.argv) < 2:

        print("Usage:")
        print("python run.py <project_path>")
        return

    project = ProjectIntelCLI.analyze(sys.argv[1])
    ReportManager(project).print_all()
    
    print_summary(project)



if __name__ == "__main__":
    main()