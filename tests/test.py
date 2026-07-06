from projectintel.scanner.project_scanner import ProjectScanner

from projectintel.analyzer.reverse_dependency import ReverseDependency
from projectintel.analyzer.cycle_detector import CycleDetector
from projectintel.analyzer.orphan_detector import OrphanDetector
from projectintel.cli.main import ProjectIntelCLI

# Change this to any repository you want to analyze
PROJECT_PATH = "/home/kishore-stalin/Documents/Projects/Project_Intel/sample_repo"


# ----------------------------
# Phase 1
# ----------------------------

scanner = ProjectScanner(PROJECT_PATH)

project = scanner.scan()

print("=" * 60)
print("PHASE 1")
print("=" * 60)

print(f"Project : {project.root_path}")
print(f"Files : {project.total_files}")
print(f"Classes : {project.total_classes}")
print(f"Functions : {project.total_functions}")

for file in project.files:

    print("\n", file.path)

    print("Classes :", file.classes)

    print("Functions :", file.functions)


# ----------------------------
# Phase 2
# ----------------------------

DependencyBuilder(project).build()

ReverseDependency(project).build()

CycleDetector(project).detect()

OrphanDetector(project).detect()

print("\n")
print("=" * 60)
print("PHASE 2")
print("=" * 60)

print("\nDependency Graph")

for source, targets in project.dependency_graph.items():

    print(f"\n{source}")

    if targets:

        for target in targets:
            print(f"   -> {target}")

    else:

        print("   No Dependencies")


print("\nReverse Dependencies")

for target, users in project.reverse_dependencies.items():

    print(f"\n{target}")

    if users:

        for user in users:
            print(f"   <- {user}")

    else:

        print("   No Reverse Dependencies")


print("\nCycles")

if project.cycles:

    for cycle in project.cycles:

        print(" -> ".join(cycle))

else:

    print("No Cycles")


print("\nOrphan Files")

if project.orphan_files:

    for file in project.orphan_files:

        print(file)

else:

    print("No Orphan Files")