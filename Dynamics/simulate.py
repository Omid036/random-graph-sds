from .step import global_step


def simulate(G, initial_state, update_rule, scheduler, T, update_mode="synchronous", **kwargs):
    """
    Run a complete simulation of the graph dynamical system.

    Parameters
    ----------
    G : networkx.Graph
        The graph topology.
    initial_state : dict
        Mapping node -> initial value at t=0.
    update_rule : callable
        Local update function: (node, G, state, **kwargs) -> new_state.
    scheduler : callable
        Scheduling function: (G, state, t, **kwargs) -> iterable of nodes.
    T : int
        Number of time steps to simulate.
    update_mode : {'synchronous', 'sequential'}, optional
        Update mode for global_step. Default is 'synchronous'.
    **kwargs
        Additional arguments passed to scheduler and update_rule.

    Returns
    -------
    trajectory : list of dict
        The complete history of the system.
        trajectory[0] is the initial_state.
        trajectory[t] is the state after step t (for t = 1, ..., T).
    """
    state = initial_state.copy()
    trajectory = [state.copy()]

    for t in range(1, T + 1):
        state = global_step(
            G, state,
            scheduler=scheduler,
            update_rule=update_rule,
            update_mode=update_mode,
            t=t,
            **kwargs
        )
        trajectory.append(state.copy())

    return trajectory
