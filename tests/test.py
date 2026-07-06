from projectintel.scanner.project_scanner import ProjectScanner
from projectintel.analyzer.dependency import CycleDetector
scanner = ProjectScanner("/home/kishore-stalin/Documents/Projects/Project_Intel/sample_repo")

project = scanner.scan_project()

print(project.total_files)

print(project.total_functions)

print(project.files)

print(project.cycles)

print(project.critical_functions)

print(project.total_classes)



print(project.cycles)

print(project.call_graph)

