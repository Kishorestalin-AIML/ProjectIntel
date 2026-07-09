# Contributing to ProjectIntel

First of all, thank you for your interest in contributing to **ProjectIntel**! 

ProjectIntel is an open-source Python toolkit for **static analysis, project understanding, and automated code insights**. Every contribution—whether it's fixing bugs, improving documentation, adding new features, or reporting issues—is greatly appreciated.

---

# Table of Contents

- Code of Conduct
- Ways to Contribute
- Getting Started
- Development Setup
- Running the Project
- Coding Guidelines
- Commit Message Guidelines
- Pull Request Process
- Reporting Bugs
- Feature Requests
- Documentation Improvements
- License

---

# Code of Conduct

Please be respectful and professional when interacting with the community.

We aim to create a welcoming and inclusive environment for everyone.

---

# Ways to Contribute

You can contribute by:

- 🐞 Fixing bugs
- ✨ Adding new features
- 📚 Improving documentation
- 🧪 Writing tests
- 🚀 Improving performance
- 🎨 Refactoring code
- 💡 Suggesting ideas
- 📝 Improving examples

---

# Getting Started

## 1. Fork the Repository

Click the **Fork** button on GitHub.

---

## 2. Clone your Fork

```bash
git clone https://github.com/Kishorestalin-AIML/ProjectIntel

cd ProjectIntel
```

---

## 3. Create a Virtual Environment

Linux/macOS

```bash
python -m venv .venv
source .venv/bin/activate
```

Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

---

## 4. Install Dependencies

```bash
pip install -U pip

pip install -e .
```

If development dependencies are added later:

```bash
pip install -r requirements-dev.txt
```

---

# Running the Project

Run the package locally:

```bash
python -m projectintel
```

or import it into Python:

```python
import projectintel
```

---

# Project Structure

```
ProjectIntel/
│
├── projectintel/
│   ├── __init__.py
│   ├── ...
│
├── tests/
│
├── README.md
├── CONTRIBUTING.md
├── LICENSE
├── pyproject.toml
└── .gitignore
```

---

# Coding Guidelines

Please follow these guidelines:

- Use Python 3.10+
- Follow PEP 8
- Use descriptive variable names
- Keep functions small and reusable
- Add comments where necessary
- Include docstrings for public functions
- Maintain backward compatibility whenever possible

Example:

```python
def analyze_project(path: str) -> dict:
    """
    Analyze the project structure.

    Parameters
    ----------
    path : str
        Path to the project directory.

    Returns
    -------
    dict
        Analysis results.
    """
```

---

# Commit Message Guidelines

Use clear commit messages.

Examples:

```
feat: add dependency graph support

fix: resolve folder traversal bug

docs: update README examples

refactor: improve parser performance

test: add parser unit tests
```

---

# Pull Request Process

Before submitting a Pull Request:

- Create a new branch

```bash
git checkout -b feature/new-feature
```

- Make your changes

- Test your changes

- Commit your work

```bash
git add .

git commit -m "feat: add project metrics"
```

- Push your branch

```bash
git push origin feature/new-feature
```

- Open a Pull Request on GitHub

Please include:

- What changed
- Why it changed
- Screenshots (if applicable)
- Related Issue Number

---

# Reporting Bugs

If you find a bug, please create a GitHub Issue including:

- Operating System
- Python Version
- Package Version
- Error Message
- Steps to Reproduce
- Expected Behavior

---

# Feature Requests

Feature requests are always welcome.

Please explain:

- What feature you need
- Why it would be useful
- Possible implementation ideas

---

# Documentation Improvements

Documentation contributions are highly appreciated.

You can improve:

- README
- Examples
- API documentation
- Tutorials
- Code comments

---

# Versioning

ProjectIntel follows Semantic Versioning.

```
MAJOR.MINOR.PATCH

Example:

1.0.0
```

- PATCH → Bug fixes
- MINOR → New features
- MAJOR → Breaking changes

---

# License

By contributing to ProjectIntel, you agree that your contributions will be licensed under the MIT License.

---

# Thank You ❤️

Thank you for helping improve ProjectIntel.

Every contribution, no matter how small, makes the project better.

Happy Coding! 🚀
