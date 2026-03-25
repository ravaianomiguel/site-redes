import json
import os
from pathlib import Path
import networkx as nx

from graphImport.fromJson import _normalize_attr


def _prepare_gexf(G: nx.Graph) -> nx.Graph:                     #kinda of lazy but quick fix for the gexf label problem because of writing problems of gexf being a bitch
    G = G.copy()
    G = nx.relabel_nodes(G, {n: str(n) for n in G.nodes()})
    for node, attrs in G.nodes(data=True):
        original_label = (
            attrs.get("label")
            or attrs.get("name")
            or attrs.get("title")
            or str(node)
        )
        attrs.pop("label", None)
        attrs.pop("name", None)
        attrs.pop("title", None)

        G.nodes[node]["label"] = str(original_label)
        for k, v in list(attrs.items()):
            if k != "label":
                G.nodes[node][k] = _normalize_attr(v)
    for u, v, attrs in G.edges(data=True):
        for k in list(attrs.keys()):
            attrs[k] = _normalize_attr(attrs[k])

    return G


def _write_json(data: dict, path: str) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2)


def graph_to_file(G: nx.Graph, fmt: str, graph_id: str | int, out_folder: str = "fileIO") -> str:
    extensions = {
        "adj_list":          ".txt",
        "m_adj_list":        ".txt",
        "edgelist":          ".txt",
        "weighted_edgelist": ".txt",
        "ntext":             ".txt",
        "gexf":              ".gexf",
        "gml":               ".gml",
        "graphml":           ".graphml",
        "node_link":         ".json",
        "d3_adj":            ".json",
        "cytoscape":         ".json",
        "graph6":            ".g6",
        "sparse6":           ".s6",
        "pajek":             ".net",
    }

    ext = extensions.get(fmt)
    if ext is None:
        raise ValueError(f"Unknown graph format: {fmt!r}")

    Path(out_folder).mkdir(parents=True, exist_ok=True)
    out = os.path.join(out_folder, f"out{graph_id}{ext}")

    writers = {
        "adj_list":          lambda: nx.write_adjlist(G, out),
        "m_adj_list":        lambda: nx.write_multiline_adjlist(G, out),
        "edgelist":          lambda: nx.write_edgelist(G, out),
        "weighted_edgelist": lambda: nx.write_weighted_edgelist(G, out),
        "ntext":             lambda: nx.write_network_text(G, out),
        "gexf":              lambda: nx.write_gexf(_prepare_gexf(G), out),
        "gml":               lambda: nx.write_gml(G, out),
        "graphml":           lambda: nx.write_graphml(G, out),
        "node_link":         lambda: _write_json(nx.node_link_data(G), out),
        "d3_adj":            lambda: _write_json(nx.adjacency_data(G), out),
        "cytoscape":         lambda: _write_json(nx.cytoscape_data(G), out),
        "graph6":            lambda: nx.write_graph6(G, out, header=True),
        "sparse6":           lambda: nx.write_sparse6(G, out, header=True),
        "pajek":             lambda: nx.write_pajek(G, out),
    }

    writers[fmt]()
    return out