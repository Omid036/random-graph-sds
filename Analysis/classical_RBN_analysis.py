"""
Analysis Module
===============

Independent analysis tools for graph dynamical system trajectories.

None of these functions mutate the trajectory.
They operate purely on the list of state dictionaries returned by the simulator.
"""

import math
from collections import Counter


def density_of_ones(trajectory):
    """
    Compute the fraction of nodes in state 1 at each time step.

    Parameters
    ----------
    trajectory : list of dict
        The state history, where each dict maps node -> state value.

    Returns
    -------
    list of float
        Density of 1s at each time step, in [0, 1].
    """
    densities = []
    for state in trajectory:
        if not state:
            densities.append(0.0)
            continue
        count = sum(1 for v in state.values() if v == 1)
        densities.append(count / len(state))
    return densities


def fixed_point_detection(trajectory):
    """
    Detect time steps where the system is in a fixed point.

    A fixed point occurs when trajectory[t] == trajectory[t+1].

    Parameters
    ----------
    trajectory : list of dict
        The state history.

    Returns
    -------
    list of int
        Time indices t where state(t) == state(t+1).
    """
    return [
        t for t in range(len(trajectory) - 1)
        if trajectory[t] == trajectory[t + 1]
    ]


def _state_to_key(state):
    """
    Convert a state dictionary to a hashable key for cycle detection.

    Parameters
    ----------
    state : dict
        A single system state.

    Returns
    -------
    tuple
        Hashable representation of the state.
    """
    try:
        return tuple(sorted(state.items()))
    except TypeError:
        # Unsortable node IDs (e.g. dicts, tuples with mixed types)
        return tuple(state.items())


def cycle_detection(trajectory):
    """
    Detect the first repeated global state in the trajectory.

    Parameters
    ----------
    trajectory : list of dict
        The state history.

    Returns
    -------
    tuple or None
        (start_index, length) of the first detected cycle, or None if
        no state repeats within the trajectory.
    """
    seen = {}
    for t, state in enumerate(trajectory):
        key = _state_to_key(state)
        if key in seen:
            return (seen[key], t - seen[key])
        seen[key] = t
    return None


def average_activity(trajectory):
    """
    Compute the number of nodes that changed state at each time step.

    Parameters
    ----------
    trajectory : list of dict
        The state history.

    Returns
    -------
    list of int
        Number of state changes at each step.
        Result length is len(trajectory) - 1.
    """
    activities = []
    for s1, s2 in zip(trajectory, trajectory[1:]):
        # Count nodes that differ between consecutive states
        all_nodes = set(s1.keys()) | set(s2.keys())
        changes = sum(1 for n in all_nodes if s1.get(n) != s2.get(n))
        activities.append(changes)
    return activities


def hamming_distance(s1, s2, nodes=None):
    """
    Compute the Hamming distance between two states.

    Parameters
    ----------
    s1, s2 : dict
        Two state dictionaries.
    nodes : iterable, optional
        Subset of nodes to compare. If None, compares all nodes.

    Returns
    -------
    int
        Number of positions where s1 and s2 differ.
    """
    if nodes is None:
        nodes = set(s1.keys()) | set(s2.keys())
    return sum(s1.get(n, 0) != s2.get(n, 0) for n in nodes)


def consensus_detection(trajectory):
    """
    Detect time steps where all nodes share the same state.

    Parameters
    ----------
    trajectory : list of dict
        The state history.

    Returns
    -------
    list of int
        Time indices t where all nodes have identical values.
    """
    return [
        t for t, state in enumerate(trajectory)
        if len(set(state.values())) <= 1
    ]


def state_entropy(trajectory):
    """
    Compute the Shannon entropy (in bits) of the state distribution
    at each time step.

    Parameters
    ----------
    trajectory : list of dict
        The state history.

    Returns
    -------
    list of float
        Entropy at each time step.
    """
    entropies = []
    for state in trajectory:
        counts = Counter(state.values())
        total = len(state)
        if total == 0:
            entropies.append(0.0)
            continue
        h = -sum(
            (c / total) * math.log2(c / total)
            for c in counts.values() if c > 0
        )
        entropies.append(h)
    return entropies


def attractor_summary(trajectory):
    """
    High-level summary of the trajectory's asymptotic behavior.

    Parameters
    ----------
    trajectory : list of dict
        The state history.

    Returns
    -------
    dict
        Dictionary containing:
        - 'fixed_points': list of fixed-point time indices
        - 'cycle': tuple (start, length) or None
        - 'consensus_steps': list of consensus time indices
        - 'final_activity': activity at the last step
        - 'final_entropy': entropy at the last step
    """
    acts = average_activity(trajectory)
    ents = state_entropy(trajectory)
    return {
        "fixed_points": fixed_point_detection(trajectory),
        "cycle": cycle_detection(trajectory),
        "consensus_steps": consensus_detection(trajectory),
        "final_activity": acts[-1] if acts else 0,
        "final_entropy": ents[-1] if ents else 0.0,
    }
