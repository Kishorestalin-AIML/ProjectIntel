# ProjectIntel

<p align="center">

**A Python toolkit for static code analysis, project understanding, dependency visualization, and automated software insights.**

Analyze Python projects, discover hidden dependencies, understand execution flow, detect unused code, and generate meaningful project reports.

</p>

---

# Features

ProjectIntel helps developers quickly understand any Python project without manually reading every source file.

## Dependency Analysis

Understand how files and modules are connected.

### What it solves

- Finds module dependencies
- Detects dependency cycles
- Shows reverse dependencies
- Identifies orphan modules

### Example

```
project/
│
├── app.py
├── auth.py
├── database.py
└── config.py
```

Output

```
app.py
 ├── auth.py
 ├── database.py
 └── config.py
```

---

## Semantic Analysis

Analyze source code structure using Python AST.

### What it solves

- Detect function calls
- Build call graphs
- Understand execution flow
- Discover entry points
- Detect critical functions

Example

```python
def login():
    validate()
    authenticate()
    dashboard()
```

Generated Call Graph

```
login
 ├── validate
 ├── authenticate
 └── dashboard
```

---

## Call Graph Generation

Automatically generates function-to-function relationships.

### Objective

Understand how execution moves through the project.

Example

```
main()

↓

load_config()

↓

connect_database()

↓

start_server()
```

---

## Execution Flow Analysis

Trace how execution moves from one function to another.

Useful for

- debugging
- maintenance
- onboarding new developers

---

## Reverse Dependency Analysis

Instead of asking

> What does this module import?

ProjectIntel answers

> Which modules depend on this file?

Example

```
database.py

↑
app.py

↑
analytics.py

↑
report.py
```

---

## Unused Function Detection

Detects functions that are never called.

Example

```python
def old_function():
    pass
```

Output

```
Unused Function Found

old_function()
```

---

## Entry Point Detection

Automatically finds

- main()
- __main__
- application starting points

Example

```python
if __name__ == "__main__":
    main()
```

---

## Project Scanner

Scans the complete Python project.

Collects

- Python files
- Packages
- Imports
- Classes
- Functions
- Statistics

---

## Report Generation

Generate reports for

- Dependency Analysis
- Semantic Analysis
- Summary Report
- Visualization Report

---

# Project Structure

```
projectintel/

├── analyzer/
│   ├── dependency/
│   └── semantic/
│
├── cli/
│
├── graph/
│
├── models/
│
├── reporter/
│
├── scanner/
│
└── utils/
```

---

# Installation

Install using pip

```bash
pip install projectintel
```

---

# Quick Start

```python
import projectintel
```

Analyze a project

```python
from projectintel.scanner.project_scanner import ProjectScanner

scanner = ProjectScanner("my_project")
scanner.scan()
```

Generate reports

```python
from projectintel.reporter.summary_report import SummaryReport

report = SummaryReport()
```

---

# Example Workflow

```
Python Project

↓

Project Scanner

↓

Dependency Analysis

↓

Semantic Analysis

↓

Call Graph

↓

Execution Flow

↓

Reports
```

---

# Modules

## Scanner

Responsible for scanning project files.

### Components

- Project Scanner
- Python Scanner
- File Scanner

---

## Analyzer

Responsible for analyzing source code.

### Dependency Analyzer

- Import Extractor
- Dependency Builder
- Cycle Detector
- Reverse Dependency
- Orphan Detector

### Semantic Analyzer

- Call Extractor
- Call Graph Builder
- Execution Flow
- Critical Function Analyzer
- Entry Point Detector
- Reverse Call Graph
- Unused Function Detector

---

## Graph

Generates graph representations.

Includes

- Dependency Graph
- Call Graph
- Execution Graph

---

## Models

Contains metadata models

Examples

- Function Metadata
- Class Metadata
- File Metadata
- Import Metadata
- Quality Models
- Project Statistics

---

## Reporter

Generates reports

- Summary Report
- Dependency Report
- Semantic Report
- Visualization Report

---

# Supported Python Versions

- Python 3.10
- Python 3.11
- Python 3.12
- Python 3.13

---

# Roadmap

Version 0.2

- HTML Reports
- Interactive Graph Viewer
- CLI Improvements

Version 0.3

- Code Complexity Analysis
- Security Analysis
- Dead Code Detection

Version 1.0

- Complete Static Analysis Platform
- Plugin System
- VS Code Integration

---

# Why ProjectIntel?

Reading thousands of lines of unfamiliar code is difficult.

ProjectIntel helps developers

- Understand large codebases
- Find dependencies
- Visualize execution
- Detect unused code
- Generate project documentation
- Speed up onboarding

---

# Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Open a Pull Request

---

# License

This project is licensed under the MIT License.

---

# Author

**Kishore Stalin**

GitHub

https://github.com/Kishorestalin-AIML

---

# Support

If you find this project useful,

⭐ Star the repository

Report bugs using GitHub Issues.
