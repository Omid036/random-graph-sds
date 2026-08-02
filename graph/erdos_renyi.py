import networkx as nx


def generate_graph(n, p, seed=None, directed=False):

    if directed:
        return nx.erdos_renyi_graph(n, p, seed=seed, directed=True)
    return nx.erdos_renyi_graph(n, p, seed=seed)