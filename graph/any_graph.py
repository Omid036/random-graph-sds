import networkx as nx


def generate_graph(source, directed=False, relabel=False):
    """
    Wrap an arbitrary graph so it follows the same interface as the other
    generators in graphs/ (erdos_renyi.py, complete.py, cycle.py, ...).

    Parameters
    ----------
    source : one of
        - an existing networkx.Graph / networkx.DiGraph, or
        - anything networkx.Graph() itself accepts as input data
          (an edge list, an adjacency dict, a numpy/scipy adjacency
          matrix, ...).
    directed : bool
        If True, the returned graph is directed (converting an
        undirected `source` if needed). If False, it is undirected.
    relabel : bool
        If True, relabel nodes to consecutive integers 0..n-1. Useful
        when `source` has non-integer or non-consecutive node labels
        and downstream code assumes a simple integer indexing.

    Returns
    -------
    networkx.Graph or networkx.DiGraph
        Always a *copy* - mutating the result never mutates `source`.
    """

    if isinstance(source, (nx.Graph, nx.DiGraph)):
        graph = source.copy()

        if directed and not graph.is_directed():
            graph = graph.to_directed()
        elif not directed and graph.is_directed():
            graph = graph.to_undirected()

    else:
        graph_class = nx.DiGraph if directed else nx.Graph
        graph = graph_class(source)

    if relabel:
        graph = nx.convert_node_labels_to_integers(graph, first_label=0)

    return graph