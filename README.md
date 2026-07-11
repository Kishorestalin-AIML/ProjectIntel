# ProjectIntel

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PyPI Version](https://img.shields.io/pypi/v/projectintel.svg)](https://pypi.org/project/projectintel/)
[![PyPI Downloads](https://img.shields.io/pypi/dm/projectintel)](https://pypi.org/project/projectintel/)

**ProjectIntel** is a static analysis toolkit for Python projects. It scans a project directory, analyzes every Python source file (`.py`), builds dependency and function call graphs, and reports architectural insights such as circular imports, orphan files, unused functions, entry points, and critical functions.

---

# Why ProjectIntel?

Understanding an unfamiliar Python codebase can take hours.

ProjectIntel automates this process by scanning an entire Python project and extracting its structure without executing any code.

It is useful for:

- Understanding open-source repositories
- Exploring unfamiliar codebases
- Software architecture analysis
- Static code inspection
- Developer onboarding
- Code documentation

---

# What ProjectIntel Analyzes

ProjectIntel performs **static analysis only on Python source files (`.py`)**.

When you provide a project folder path, ProjectIntel:

- Recursively scans every `.py` file.
- Extracts imports, classes, and functions.
- Builds dependency relationships.
- Creates function call graphs.
- Detects entry points.
- Detects circular imports.
- Detects orphan files.
- Detects unused functions.

The following files and folders are ignored during analysis:

- `README.md`
- `.txt`
- `.json`
- `.csv`
- Images
- HTML files
- CSS files
- `venv`
- `__pycache__`
- `.git`

---

# Features

- Recursive project scanning
- Python AST parsing
- Import analysis
- Dependency graph generation
- Reverse dependency analysis
- Circular dependency detection
- Function call graph
- Entry point detection
- Execution flow tracing
- Critical function ranking
- Unused function detection
- Terminal-based reporting
- Python API support

---

# Installation

Requires Python **3.10+**

```bash
pip install projectintel
```

To use the development version:

```bash
git clone https://github.com/Kishorestalin-AIML/ProjectIntel.git
cd ProjectIntel
pip install -e .
```

---

# Usage

## Command Line

Provide the **root folder of your Python project**.

```bash
python run.py /path/to/project
```

Example:

```bash
python run.py ./sample_project
```

ProjectIntel will recursively scan the folder and analyze every `.py` file found inside it.

---

## Python API

```python
from projectintel.scanner.project_scanner import ProjectScanner
from projectintel.analyzer.dependency import (
    DependencyBuilder,
    ReverseDependency,
    CycleDetector,
    OrphanDetector,
)
from projectintel.analyzer.semantic import SemanticAnalyzer

# Path to the Python project
project_path = "./sample_project"

# Scan the project
scanner = ProjectScanner(project_path)
project = scanner.scan_project()

# Dependency analysis
DependencyBuilder(project).build()
ReverseDependency(project).build()
CycleDetector(project).detect()
OrphanDetector(project).detect()

# Semantic analysis
SemanticAnalyzer(project).analyze()

# Display results
print(project.total_files)
print(project.total_functions)
print(project.cycles)
print(project.orphan_files)
```

---

# Analysis Workflow

```
Project Folder
        │
        ▼
Scan all .py files
        │
        ▼
Extract
• Imports
• Classes
• Functions
        │
        ▼
Dependency Analysis
        │
        ▼
Call Graph Analysis
        │
        ▼
Project Reports
```

---

# Sample Output

```
==================================================
            PROJECTINTEL ANALYSIS REPORT
==================================================

Project Path:
sample_project/

----------------------------------------
Project Summary
----------------------------------------

Python Files          : 8
Classes               : 5
Functions             : 42
Imports               : 37

----------------------------------------
Dependency Analysis
----------------------------------------

Circular Imports      : 1
Orphan Files          : 2

Circular Dependency:

database.py
   ↓
users.py
   ↓
database.py

Orphan Files:

analytics.py
helpers.py

----------------------------------------
Semantic Analysis
----------------------------------------

Entry Points:

main.py

Critical Functions

Auth.login                 Score: 8
Database.connect           Score: 6
User.load_profile          Score: 5

Unused Functions

debug_print()
old_login()

==================================================
Analysis Completed Successfully
==================================================
```

---

# Project Architecture

| Phase | Description |
|------|-------------|
| Discovery | Scan every `.py` file in the project folder |
| Parsing | Extract imports, classes, and functions using Python AST |
| Dependency Analysis | Build dependency and reverse dependency graphs |
| Semantic Analysis | Build call graphs and execution flow |
| Reporting | Display project insights in the terminal |

---
# ProjectIntel API Reference

This document describes the public classes, methods, and analysis modules available in ProjectIntel.

---

# Scanner Module

## ProjectScanner

Scans an entire Python project and extracts metadata from every `.py` file.

### Constructor

```python
ProjectScanner(root_path: str)
```

### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| root_path | str | Root directory of the Python project to analyze. |

---

### Methods

#### scan_project()

```python
scan_project() -> ProjectMetadata
```

Scans the supplied project directory recursively.

### Performs

- Finds every Python source file (`.py`)
- Skips
  - `venv`
  - `.git`
  - `__pycache__`
- Parses files using Python AST
- Extracts
  - imports
  - classes
  - functions

Returns a populated `ProjectMetadata` object.

---

# Dependency Analysis

## DependencyBuilder

Builds the project dependency graph.

### Constructor

```python
DependencyBuilder(project)
```

### Methods

#### build()

```python
build()
```

Creates

```
file.py
    ↓
dependency.py
```

Stores results inside

```python
project.dependency_graph
```

---

## ReverseDependency

Builds reverse dependency relationships.

### Constructor

```python
ReverseDependency(project)
```

### Methods

#### build()

Creates

```
dependency.py
      ↓
files importing it
```

Stores results in

```python
project.reverse_dependencies
```

---

## CycleDetector

Detects circular imports.

### Constructor

```python
CycleDetector(project)
```

### Methods

#### detect()

Finds dependency cycles such as

```
A.py
 ↓
B.py
 ↓
A.py
```

Stores results in

```python
project.cycles
```

---

## OrphanDetector

Finds files that are never imported.

### Constructor

```python
OrphanDetector(project)
```

### Methods

#### detect()

Stores

```python
project.orphan_files
```

---

# Semantic Analysis

## SemanticAnalyzer

Runs the complete semantic analysis pipeline.

### Constructor

```python
SemanticAnalyzer(project)
```

### Methods

#### analyze()

Executes

- CallGraphBuilder
- ReverseCallGraph
- EntryPointDetector
- ExecutionFlow
- CriticalFunctionAnalyzer
- UnusedFunctionDetector

---

# Call Graph

## CallGraphBuilder

Builds relationships between functions.

Example

```
main()

↓

login()

↓

validate_user()

↓

database_connect()
```

Output

```python
project.call_graph
```

---

## ReverseCallGraph

Builds reverse function relationships.

Example

```
database_connect()

↑

login()

↑

main()
```

Output

```python
project.reverse_call_graph
```

---

# Entry Point Detection

## EntryPointDetector

Finds Python entry points.

Detects

```python
if __name__ == "__main__":
```

Stores

```python
project.entry_points
```

---

# Execution Flow

## ExecutionFlow

Traverses the call graph beginning at each entry point.

Stores

```python
project.execution_flow
```

---

# Critical Function Analyzer

## CriticalFunctionAnalyzer

Ranks functions according to graph connectivity.

Score

```
Incoming Calls
      +
Outgoing Calls
```

Stores

```python
project.critical_functions
```

---

# Unused Function Detector

## UnusedFunctionDetector

Finds functions that are never called.

Stores

```python
project.unused_functions
```

---

# Project Metadata

The analysis results are stored in a `ProjectMetadata` object.

## Important Attributes

| Attribute | Description |
|------------|-------------|
| files | List of scanned Python files |
| total_files | Number of Python files |
| total_classes | Number of classes |
| total_functions | Number of functions |
| dependency_graph | Module dependency graph |
| reverse_dependencies | Reverse dependency graph |
| cycles | Circular imports |
| orphan_files | Files never imported |
| call_graph | Function call graph |
| reverse_call_graph | Reverse function graph |
| entry_points | Project entry points |
| execution_flow | Execution paths |
| critical_functions | Ranked important functions |
| unused_functions | Dead functions |

---

# Typical Usage

```python
from projectintel.scanner.project_scanner import ProjectScanner
from projectintel.analyzer.dependency import (
    DependencyBuilder,
    ReverseDependency,
    CycleDetector,
    OrphanDetector
)
from projectintel.analyzer.semantic import SemanticAnalyzer

scanner = ProjectScanner("./sample_project")
project = scanner.scan_project()

DependencyBuilder(project).build()
ReverseDependency(project).build()
CycleDetector(project).detect()
OrphanDetector(project).detect()

SemanticAnalyzer(project).analyze()

print(project.total_files)
print(project.cycles)
print(project.call_graph)
```

---

# Analysis Pipeline

```
Project Folder
      │
      ▼
ProjectScanner
      │
      ▼
DependencyBuilder
      │
      ▼
ReverseDependency
      │
      ▼
CycleDetector
      │
      ▼
OrphanDetector
      │
      ▼
SemanticAnalyzer
      │
      ▼
ProjectMetadata
```


# Contributing

1. Fork the repository.
2. Create a new branch.

```bash
git checkout -b feature/my-feature
```

3. Commit your changes.

```bash
git commit -m "Add new feature"
```

4. Push the branch.

```bash
git push origin feature/my-feature
```

5. Open a Pull Request.

---

# License

This project is licensed under the MIT License.

See the `LICENSE` file for more information.

---

# Author

**Kishore Stalin**

GitHub: https://github.com/Kishorestalin-AIML

PyPI: https://pypi.org/project/projectintel/
