import networkx as nx
from dataclasses import dataclass


@dataclass
class GraphInstance:
    graph: nx.Graph
    n: int
    p: float
    seed: int


def generate_graph(n, p, seed=None):
    """
    Generate an Erdős–Rényi random graph G(n,p).
    """
    return nx.gnp_random_graph(n, p, seed=seed)


def make_graph_instance(n, p, seed=None):
    """
    Generate a graph and store its parameters.
    """
    g = generate_graph(n, p, seed)

    return GraphInstance(
        graph=g,
        n=n,
        p=p,
        seed=seed
    )


def random_def_p(n, p_values, base_seed=0):
    """
    Generate one graph for each value of p.
    """
    graphs = []

    for i, p in enumerate(p_values):
        seed = base_seed + i

        graphs.append(
            make_graph_instance(n, p, seed)
        )

    return graphs


def graph_statistics(g):
    """
    Return basic statistics of a graph.
    """
    n = g.number_of_nodes()
    edges = g.number_of_edges()

    if n > 0:
        average_degree = sum(dict(g.degree()).values()) / n
    else:
        average_degree = 0

    return {
        "n_nodes": n,
        "n_edges": edges,
        "average_degree": average_degree,
        "connected": nx.is_connected(g) if n > 0 else False
    }