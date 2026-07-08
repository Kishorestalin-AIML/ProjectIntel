from projectintel.scanner.project_scanner import ProjectScanner

from projectintel.analyzer.semantic.call_graph_builder import CallGraphBuilder
from projectintel.analyzer.semantic.reverse_call_graph import ReverseCallGraph
from projectintel.analyzer.semantic.entry_point_detector import EntryPointDetector
from projectintel.analyzer.semantic.execution_flow import ExecutionFlow
from projectintel.analyzer.semantic.critical_function_analyzer import CriticalFunctionAnalyzer
from projectintel.analyzer.semantic.unused_function_detector import UnusedFunctionDetector

PROJECT_PATH = "/home/kishore-stalin/Documents/Projects/Project_Intel/sample_repo"

project = ProjectScanner(PROJECT_PATH).scan_project()

CallGraphBuilder(project).build()
ReverseCallGraph(project).build()
EntryPointDetector(project).detect()
ExecutionFlow(project).build()
CriticalFunctionAnalyzer(project).analyze()
UnusedFunctionDetector(project).detect()

print("=" * 60)
print("CALL GRAPH")
print("=" * 60)

for func, calls in project.call_graph.items():
    print(f"{func} -> {calls}")

print("\nENTRY POINTS")
print(project.entry_points)

print("\nEXECUTION FLOW")
print(project.execution_flow)

print("\nCRITICAL FUNCTIONS")
print(project.critical_functions)

print("\nUNUSED FUNCTIONS")
print(project.unused_functions)