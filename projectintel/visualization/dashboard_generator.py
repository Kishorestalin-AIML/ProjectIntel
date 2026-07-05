from pathlib import Path


class DashboardGenerator:
    """
    Generates a complete HTML dashboard for the project.

    The dashboard combines outputs from
    every completed phase into one page.
    """

    def __init__(self, project):

        self.project = project

    def generate(self, output_file="project_dashboard.html"):

        html = f"""
<!DOCTYPE html>

<html>

<head>

<meta charset="UTF-8">

<title>ProjectIntel Dashboard</title>

<style>

body {{
    font-family: Arial, sans-serif;
    margin:40px;
    background:#f5f5f5;
}}

h1 {{
    color:#2c3e50;
}}

h2 {{
    margin-top:40px;
}}

.card {{

    background:white;

    padding:20px;

    margin-bottom:25px;

    border-radius:10px;

    box-shadow:0 0 8px rgba(0,0,0,.1);
}}

img {{

    max-width:100%;

    border:1px solid #ccc;
}}

table {{

    border-collapse:collapse;

    width:100%;
}}

th,td {{

    border:1px solid #ddd;

    padding:8px;
}}

th {{

    background:#34495e;

    color:white;
}}

</style>

</head>

<body>

<h1>ProjectIntel Dashboard</h1>

<div class="card">

<h2>Project Summary</h2>

<p><b>Root Path:</b> {self.project.root_path}</p>

<p><b>Total Files:</b> {self.project.total_files}</p>

<p><b>Total Classes:</b> {self.project.total_classes}</p>

<p><b>Total Functions:</b> {self.project.total_functions}</p>

</div>

<div class="card">

<h2>Dependency Graph</h2>

<img src="{self.project.dependency_graph_image}">

</div>

<div class="card">

<h2>Function Call Graph</h2>

<img src="{self.project.call_graph_image}">

</div>

<div class="card">

<h2>Execution Flow</h2>

<img src="{self.project.execution_flow_image}">

</div>

<div class="card">

<h2>Entry Points</h2>

<ul>
"""

        for func in self.project.entry_points:

            html += f"<li>{func}</li>"

        html += """

</ul>

</div>

<div class="card">

<h2>Critical Functions</h2>

<table>

<tr>

<th>Function</th>

<th>Score</th>

</tr>

"""

        for func, score in self.project.critical_functions:

            html += f"""
<tr>

<td>{func}</td>

<td>{score}</td>

</tr>
"""

        html += """

</table>

</div>

<div class="card">

<h2>Unused Functions</h2>

<ul>

"""

        for func in self.project.unused_functions:

            html += f"<li>{func}</li>"

        html += """

</ul>

</div>

<div class="card">

<h2>Orphan Files</h2>

<ul>

"""

        for file in self.project.orphan_files:

            html += f"<li>{file}</li>"

        html += """

</ul>

</div>

</body>

</html>

"""

        output_path = Path(output_file)

        output_path.write_text(html, encoding="utf-8")

        return str(output_path.resolve())