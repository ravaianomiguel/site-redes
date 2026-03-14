import json
from pathlib import Path
import networkx as nx
def read_json_graph(input_path: str, directed: bool = False, encoding: str = "utf-8") -> nx.Graph: #reads the json file and parses it, if no file is detected returms an error
    path = Path(input_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    with open(path, encoding=encoding) as fh:
        data = json.load(fh)
    return _build_graph(data, directed=directed)
def _build_graph(data: dict, directed: bool = False) -> nx.Graph:   #transforms the input json file in a netx graph file that can be transformed in any graph file that netx supports and exported.
    if "nodes" in data and ("edges" in data or "links" in data):
        edge_key = "edges" if "edges" in data else "links"
        return nx.node_link_graph(data, edges=edge_key)
    if "adjacency" in data:
        return nx.adjacency_graph(data)
    if "edges" in data:
        G = nx.DiGraph() if directed else nx.Graph()
        for edge in data["edges"]:
            edge = edge.copy()
            src = edge.pop("source")
            tgt = edge.pop("target")
            G.add_edge(src, tgt, **edge)
        return G
    raise ValueError(
    )