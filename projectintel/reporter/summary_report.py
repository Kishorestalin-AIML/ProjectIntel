class SummaryReport:
    """
    Prints the Phase 1 repository summary.
    """

    def __init__(self, project):
        self.project = project

    def print(self):

        print("\n========== PROJECT SUMMARY ==========\n")

        print(f"Project   : {self.project.root_path}")
        print(f"Files     : {self.project.total_files}")
        print(f"Classes   : {self.project.total_classes}")
        print(f"Functions : {self.project.total_functions}")

        print("\n------------- FILES -------------\n")

        for file in self.project.files:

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