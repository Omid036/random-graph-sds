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