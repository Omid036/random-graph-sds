"""
    Synchronous scheduler.

    Returns ALL nodes in the graph. The simulator updates every node
    simultaneously from the state at the beginning of the time step.

    Parameters
    ----------
    G : networkx.Graph
        The graph topology.
    state : dict
        Current global state (unused, kept for interface consistency).
    t : int
        Current time step (unused, kept for interface consistency).
    **kwargs
        Additional keyword arguments (ignored).

    Returns
    -------
    list
        List of all node IDs in G.
    """

def synchronous_scheduler(G, state, t, **kwargs):
    
    return list(G.nodes())