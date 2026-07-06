from projectintel.scanner.project_scanner import ProjectScanner

PROJECT_PATH = "/home/kishore-stalin/Documents/Projects/Project_Intel/sample_repo"

project = ProjectScanner(PROJECT_PATH).scan_project()

print("=" * 70)
print("PROJECT INFORMATION")
print("=" * 70)

print(project.root_path)
print(project.total_files)
print(project.total_classes)
print(project.total_functions)

for file in project.files:

    print("\n" + "=" * 70)
    print(file.path)
    print("=" * 70)

    print("Imports")
    print(file.imports)

    print("\nClasses")
    print(file.classes)

    print("\nFunctions")
    print(file.functions)