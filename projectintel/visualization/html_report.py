from pathlib import Path


class HTMLReport:

    def __init__(self, project):
        self.project = project

    def generate(self, output_file="projectintel_report.html"):

        template = (
            Path(__file__).parent
            / "templates"
            / "html_report.html"
        )

        html = template.read_text(encoding="utf-8")

        html = html.replace(
            "{{TOTAL_FILES}}",
            str(self.project.total_files)
        )

        html = html.replace(
            "{{TOTAL_CLASSES}}",
            str(self.project.total_classes)
        )

        html = html.replace(
            "{{TOTAL_FUNCTIONS}}",
            str(self.project.total_functions)
        )

        Path(output_file).write_text(html, encoding="utf-8")

        return output_file