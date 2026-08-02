


def global_step(G, state, scheduler, update_rule, update_mode="synchronous", t=0, **kwargs):
    """
    Execute one global time step.

    Parameters
    ----------
    G : networkx.Graph
        The graph topology.
    state : dict
        Current global state mapping node -> value.
    scheduler : callable
        Function with signature (G, state, t, **kwargs) -> iterable of nodes.
    update_rule : callable
        Function with signature (node, G, state, **kwargs) -> new_state.
    update_mode : {'synchronous', 'sequential'}, optional
        - 'synchronous': all selected nodes are updated from the state at the
          beginning of the step (snapshot). This is the classical RBN mode.
        - 'sequential': nodes are updated one by one in the order returned by
          the scheduler, with each update immediately visible to the next.
    t : int, optional
        Current time step index, passed to the scheduler.
    **kwargs
        Additional arguments passed to scheduler and update_rule.

    Returns
    -------
    new_state : dict
        The state after completing this global step.
    """
    if update_mode not in {"synchronous", "sequential"}:
        raise ValueError("update_mode must be 'synchronous' or 'sequential'")

    # Obtain the update order from the scheduler
    nodes = list(scheduler(G, state, t=t, **kwargs))

    if update_mode == "synchronous":
        # Snapshot the state so every update rule sees the same stage input
        stage_state = state.copy()
        new_values = {
            node: update_rule(node, G, stage_state, **kwargs) for node in nodes
        }
        new_state = state.copy()
        new_state.update(new_values)
    else:  # sequential
        new_state = state.copy()
        for node in nodes:
            new_state[node] = update_rule(node, G, new_state, **kwargs)

    return new_state
