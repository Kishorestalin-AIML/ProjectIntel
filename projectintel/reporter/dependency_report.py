class DependencyReport:
    """
    Prints all Phase 2 dependency analysis.
    """

    def __init__(self, project):
        self.project = project

    def print(self):

        print("\n========== PHASE 2 ==========\n")

        print("Dependency Graph")

        for source, targets in self.project.dependency_graph.items():

            print(source)

            if targets:

                for target in targets:
                    print(f"   -> {target}")

            else:
                print("   No Dependencies")

        print("\nReverse Dependencies")

        for target, users in self.project.reverse_dependencies.items():

            print(target)

            if users:

                for user in users:
                    print(f"   <- {user}")

            else:
                print("   No Reverse Dependencies")

        print("\nCycles")

        if self.project.cycles:

            for cycle in self.project.cycles:
                print(" -> ".join(cycle))

        else:
            print("No Cycles")

        print("\nOrphan Files")

        if self.project.orphan_files:

            for file in self.project.orphan_files:
                print(file)

        else:
            print("No Orphan Files")