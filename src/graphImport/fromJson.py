import json
from pathlib import Path
import networkx as nx


def read_json_graph(input_path: str, directed: bool = False, encoding: str = "utf-8") -> nx.Graph: #reads and parsers the json file
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    with open(path, encoding=encoding) as fh:
        data = json.load(fh)
    return _build_graph(data, directed=directed)
def _build_graph(data: dict, directed: bool = False) -> nx.Graph: #build the parsed files to netx friendly
    G = nx.DiGraph() if directed else nx.Graph()
    if "nodes" in data and ("edges" in data or "links" in data):
        edge_key = "edges" if "edges" in data else "links"
        G = nx.node_link_graph(data, edges=edge_key, directed=directed)
    elif "adjacency" in data:
        G = nx.adjacency_graph(data)

    elif "edges" in data:
        for edge in data["edges"]:
            edge = edge.copy()
            src = edge.pop("source")
            tgt = edge.pop("target")
            G.add_edge(src, tgt, **edge)
    else:
        raise ValueError(
            "Unrecognised JSON graph format. Expected keys: "
            "'nodes'+'edges'/'links', 'adjacency', or bare 'edges'."
        )
    #fix for GEXF export ensure every node has an explicit 'label'
    for node, attrs in G.nodes(data=True):
        if "label" not in attrs:
            attrs["label"] = attrs.get("name", str(node))
    return G
