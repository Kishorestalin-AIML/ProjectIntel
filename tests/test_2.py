from projectintel.scanner.project_scanner import ProjectScanner

from projectintel.analyzer.dependency.dependency_builder import DependencyBuilder
from projectintel.analyzer.dependency.reverse_dependency import ReverseDependency
from projectintel.analyzer.dependency.cycle_detector import CycleDetector
from projectintel.analyzer.dependency.orphan_detector import OrphanDetector

PROJECT_PATH = "/home/kishore-stalin/Documents/Projects/Project_Intel/sample_repo"

project = ProjectScanner(PROJECT_PATH).scan_project()

DependencyBuilder(project).build()
ReverseDependency(project).build()
CycleDetector(project).detect()
OrphanDetector(project).detect()

print("=" * 60)
print("DEPENDENCY GRAPH")
print("=" * 60)

for file, deps in project.dependency_graph.items():
    print(f"{file}")
    for dep in deps:
        print(f"   -> {dep}")

print("\nREVERSE DEPENDENCIES")
print("=" * 60)

for file, users in project.reverse_dependencies.items():
    print(f"{file}")
    for user in users:
        print(f"   <- {user}")

print("\nCYCLES")
print(project.cycles)

print("\nORPHAN FILES")
print(project.orphan_files)