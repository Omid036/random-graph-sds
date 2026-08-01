from .states import state_to_tuple

def find_cycle(history):
    """
    Find the first repeated state in an SDS history.

    Returns a dictionary containing:
        transient_length
        cycle_length
        cycle_start
        cycle_states

    Returns None if no cycle is detected.
    """

    seen = {}

    for t, state in enumerate(history):

        key = state_to_tuple(state)

        if key in seen:

            cycle_start = seen[key]
            cycle_length = t - cycle_start

            cycle_states = history[
                cycle_start:t
            ]

            return {
                "transient_length": cycle_start,
                "cycle_length": cycle_length,
                "cycle_start": cycle_start,
                "cycle_states": cycle_states
            }

        seen[key] = t

    return None


def is_fixed_point(sds, state):
    """
    Check whether x is a fixed point:

        F(x) = x
    """

    return sds.step(state) == state


def find_fixed_points(sds):
    """
    Find all fixed points.

    This is intended for small n because the
    state space has size 2^n.
    """

    from itertools import product

    nodes = sorted(sds.graph.nodes())
    n = len(nodes)

    fixed_points = []

    for values in product([0, 1], repeat=n):

        state = {
            nodes[i]: values[i]
            for i in range(n)
        }

        if is_fixed_point(sds, state):
            fixed_points.append(state)

    return fixed_points