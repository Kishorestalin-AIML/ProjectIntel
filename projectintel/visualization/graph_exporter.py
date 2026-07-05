from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx


class GraphExporter:
    """
    Exports NetworkX graphs as image files.

    Supported Formats
    -----------------
    - PNG
    - JPG
    - SVG (future)
    - PDF (future)
    """

    def __init__(self, output_dir="output"):

        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def export(
        self,
        graph: nx.DiGraph,
        filename: str,
        title: str,
    ):
        """
        Save a graph as a PNG image.

        Parameters
        ----------
        graph : nx.DiGraph

        filename : str

        title : str

        Returns
        -------
        str
            Full path of generated image.
        """

        filepath = self.output_dir / filename

        plt.figure(figsize=(14, 10))

        position = nx.spring_layout(
            graph,
            seed=42,
            k=1.0,
        )

        nx.draw_networkx_nodes(
            graph,
            position,
            node_size=2200,
        )

        nx.draw_networkx_edges(
            graph,
            position,
            arrows=True,
            arrowsize=20,
        )

        nx.draw_networkx_labels(
            graph,
            position,
            font_size=8,
        )

        plt.title(title)

        plt.axis("off")

        plt.tight_layout()

        plt.savefig(filepath, dpi=300)

        plt.close()

        return str(filepath)