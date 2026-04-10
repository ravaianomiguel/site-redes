import json
from pathlib import Path
import networkx as nx


def _normalize_attr(value):     #normalizes all the attributtes to work with all formats
    if isinstance(value, bool):
        return value
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return value
    if isinstance(value, (list, dict, set)):
        return json.dumps(value)
    if value is None:
        return "none"
    return str(value)


def read_json_graph(                #reads the json file
    input_path: str,
    directed: bool = False,
    encoding: str = "utf-8",
) -> nx.Graph:
    path = Path(input_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    with open(path, encoding=encoding) as fh:
        data = json.load(fh)

    return _build_graph(data, directed=directed)


def _build_graph(data: dict, directed: bool = False) -> nx.Graph:   #builds a netx file 
    G: nx.Graph

    if "nodes" in data and ("edges" in data or "links" in data):
        edge_key = "edges" if "edges" in data else "links"
        G = nx.node_link_graph(data, edges=edge_key, directed=directed)

    elif "adjacency" in data:
        G = nx.adjacency_graph(data)

    elif "edges" in data:
        G = nx.DiGraph() if directed else nx.Graph()
        for edge in data["edges"]:
            edge = edge.copy()
            src = str(edge.pop("source"))
            tgt = str(edge.pop("target"))
            G.add_edge(src, tgt, **{k: _normalize_attr(v) for k, v in edge.items()})

    else:
        raise ValueError(
            "Unrecognised JSON graph format. "
            "Expected keys: 'nodes'+'edges'/'links', 'adjacency', or bare 'edges'."
        )
    mapping = {}
    for node, attrs in G.nodes(data=True):
        for k, v in list(attrs.items()):
            G.nodes[node][k] = _normalize_attr(v)
            if k == "name": 
                mapping[node] = _normalize_attr(v)

    for u, v, attrs in G.edges(data=True):
        for k in list(attrs.keys()):
            attrs[k] = _normalize_attr(attrs[k])

    return nx.relabel_nodes(G,mapping)