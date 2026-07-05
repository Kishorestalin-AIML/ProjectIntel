class SemanticReport:

    def __init__(self, project):

        self.project = project

    def print(self):

        print("\n========== PHASE 3 ==========\n")

        print("Call Graph\n")

        for function, calls in self.project.call_graph.items():

            print(function)

            if calls:

                for call in calls:
                    print(f"   -> {call}")

            else:
                print("   No Calls")

            print()

        print("\nReverse Call Graph\n")

        for function, callers in self.project.reverse_call_graph.items():

            print(function)

            if callers:

                for caller in callers:
                    print(f"   <- {caller}")

            else:
                print("   No Callers")

            print()

        print("\nExecution Flow\n")

        if self.project.execution_flow:

            for entry, flow in self.project.execution_flow.items():

                print(entry)

            for func in flow:

                print(f"   -> {func}")

            print()

        else:

            print("None")
        
        print("\nCritical Functions\n")

        if self.project.critical_functions:

            for function, score in self.project.critical_functions:

                print(f"{function:<30} Score : {score}")

        else:

            print("None")
        print("\nUnused Functions\n")

        if self.project.unused_functions:

            for function in self.project.unused_functions:

                print(f" - {function}")

        else:

            print("None")
        