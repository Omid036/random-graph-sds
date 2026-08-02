"""
Visualization Module
====================

Separate plotting utilities for graph dynamical systems.

Completely decoupled from simulation logic.
"""

import matplotlib.pyplot as plt
import networkx as nx



def draw_graph(G, state, pos=None, node_size=300, with_labels=True, ax=None, **kwargs):
    """
    Draw the graph with nodes colored by their Boolean state.

    State 0 is rendered as white, state 1 as black.
    Intermediate values are shown in grayscale.

    Parameters
    ----------
    G : networkx.Graph
        The graph topology.
    state : dict
        Mapping node -> state value.
    pos : dict, optional
        Pre-computed node positions. If None, spring_layout is used.
    node_size : int, optional
        Size of nodes. Default is 300.
    with_labels : bool, optional
        Whether to draw node labels. Default is True.
    ax : matplotlib.axes.Axes, optional
        Axes to draw on. If None, a new figure is created.
    **kwargs
        Additional arguments passed to networkx.draw.

    Returns
    -------
    pos : dict
        The node positions used for drawing (useful for consistent layouts).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=(6, 6))

    if pos is None:
        pos = nx.spring_layout(G, seed=42)

    # Map state values to grayscale: 0 -> white (1.0), 1 -> black (0.0)
    node_colors = []
    for node in G.nodes():
        val = state.get(node, 0)
        # Clamp to [0, 1] for grayscale
        gray = 1.0 - float(val)
        node_colors.append(gray)

    nx.draw(
        G,
        pos,
        node_color=node_colors,
        cmap=plt.cm.gray,
        vmin=0.0,
        vmax=1.0,
        node_size=node_size,
        with_labels=with_labels,
        edgecolors='black',
        linewidths=1.0,
        ax=ax,
        **kwargs
    )

    return pos


def plot_density_of_ones(trajectory, ax=None, **kwargs):
    """
    Plot the fraction of nodes in state 1 over time.

    Parameters
    ----------
    trajectory : list of dict
        The state history.
    ax : matplotlib.axes.Axes, optional
        Axes to plot on. If None, a new figure is created.
    **kwargs
        Additional arguments passed to ax.plot.

    Returns
    -------
    ax : matplotlib.axes.Axes
        The axes containing the plot.
    """
    from Analysis import density_of_ones

    if ax is None:
        fig, ax = plt.subplots(figsize=(8, 4))

    densities = density_of_ones(trajectory)
    ax.plot(range(len(trajectory)), densities, **kwargs)
    ax.set_xlabel("Time Step")
    ax.set_ylabel("Fraction of Nodes in State 1")
    ax.set_title("Density of Ones Over Time")
    ax.set_ylim(-0.05, 1.05)
    ax.grid(True, alpha=0.3)

    return ax


def plot_activity(trajectory, ax=None, **kwargs):
    """
    Plot the number of nodes that changed state at each time step.

    Parameters
    ----------
    trajectory : list of dict
        The state history.
    ax : matplotlib.axes.Axes, optional
        Axes to plot on. If None, a new figure is created.
    **kwargs
        Additional arguments passed to ax.plot.

    Returns
    -------
    ax : matplotlib.axes.Axes
        The axes containing the plot.
    """
    from Analysis import average_activity

    if ax is None:
        fig, ax = plt.subplots(figsize=(8, 4))

    activities = average_activity(trajectory)
    steps = range(1, len(trajectory))
    ax.plot(steps, activities, marker='o', markersize=3, **kwargs)
    ax.set_xlabel("Time Step")
    ax.set_ylabel("Number of State Changes")
    ax.set_title("System Activity Over Time")
    ax.grid(True, alpha=0.3)

    return ax


def plot_node_evolution(trajectory, node_subset=None, ax=None, **kwargs):
    """
    Plot the state trajectory of individual nodes.

    Parameters
    ----------
    trajectory : list of dict
        The state history.
    node_subset : list, optional
        List of node IDs to plot. If None, all nodes are plotted.
    ax : matplotlib.axes.Axes, optional
        Axes to plot on. If None, a new figure is created.
    **kwargs
        Additional arguments passed to ax.plot.

    Returns
    -------
    ax : matplotlib.axes.Axes
        The axes containing the plot.
    """

    from Analysis import state_entropy

    if ax is None:
        fig, ax = plt.subplots(figsize=(8, 5))

    if node_subset is None:
        node_subset = sorted(trajectory[0].keys())

    for node in node_subset:
        vals = [state.get(node, 0) for state in trajectory]
        ax.plot(range(len(trajectory)), vals, label=str(node), alpha=0.7, **kwargs)

    ax.set_xlabel("Time Step")
    ax.set_ylabel("State")
    ax.set_title("Node State Evolution")
    ax.set_ylim(-0.1, 1.1)
    ax.grid(True, alpha=0.3)

    if len(node_subset) <= 10:
        ax.legend(bbox_to_anchor=(1.05, 1), loc="upper left")

    return ax


def plot_state_entropy(trajectory, ax=None, **kwargs):
    """
    Plot the Shannon entropy of the state distribution over time.

    Parameters
    ----------
    trajectory : list of dict
        The state history.
    ax : matplotlib.axes.Axes, optional
        Axes to plot on. If None, a new figure is created.
    **kwargs
        Additional arguments passed to ax.plot.

    Returns
    -------
    ax : matplotlib.axes.Axes
        The axes containing the plot.
    """

    from Analysis import state_entropy

    if ax is None:
        fig, ax = plt.subplots(figsize=(8, 4))

    entropies = state_entropy(trajectory)
    ax.plot(range(len(trajectory)), entropies, **kwargs)
    ax.set_xlabel("Time Step")
    ax.set_ylabel("Entropy (bits)")
    ax.set_title("State Entropy Over Time")
    ax.grid(True, alpha=0.3)

    return ax
