import networkx as nx
import json

def graph_to_file(G, type, id):
    extensions = {
        "adj_list": ".txt",
        "m_adj_list": ".txt",
        "edgelist": ".txt",
        "weighted_edgelist": ".txt",
        "ntext": ".txt",
        "gexf": ".gexf",
        "gml": ".gml",
        "graphml": ".graphml",
        "node_link": ".json",
        "d3_adj": ".json",
        "cytoscape": ".json",
        "graph6": ".g6",
        "sparse6": ".s6",
        "pajek": ".pajek",
    }

    ext = extensions.get(type)
    if ext is None:
        raise ValueError(f"Unknown graph type: {type}")

    out = f"fileIO/out{id}{ext}"

    writers = {
        "adj_list":          lambda: nx.write_adjlist(G, out),
        "m_adj_list":        lambda: nx.write_multiline_adjlist(G, out),
        "edgelist":          lambda: nx.write_edgelist(G, out),
        "weighted_edgelist": lambda: nx.write_weighted_edgelist(G, out),
        "ntext":             lambda: nx.write_network_text(G, out),
        "gexf":              lambda: nx.write_gexf(G, out),
        "gml":               lambda: nx.write_gml(G, out),
        "graphml":           lambda: nx.write_graphml(G, out),
        "node_link":         lambda: json.dump(nx.node_link_data(G), open(out, 'w')),
        "d3_adj":            lambda: json.dump(nx.adjacency_data(G), open(out, 'w')),
        "cytoscape":         lambda: json.dump(nx.cytoscape_data(G), open(out, 'w')),
        "graph6":            lambda: nx.write_graph6(G, out),
        "sparse6":           lambda: nx.write_sparse6(G, out),
        "pajek":             lambda: nx.write_pajek(G, out),
    }

    writers[type]()
    return ext