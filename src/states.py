import random


def make_random_initial_state(g, seed=None):
    """
    Generate a random binary state for every vertex.
    """
    rng = random.Random(seed)

    return {
        v: rng.randint(0, 1)
        for v in g.nodes()
    }


def copy_state(state):
    """
    Return a copy of a state.
    """
    return state.copy()


def state_to_tuple(state, nodes=None):
    """
    Convert a state dictionary into a tuple.

    The ordering of nodes is fixed so that states
    can be compared and stored in sets/dictionaries.
    """
    if nodes is None:
        nodes = sorted(state.keys())

    return tuple(state[v] for v in nodes)


def hamming_distance(state_a, state_b):
    """
    Number of vertices whose states are different.
    """
    return sum(
        state_a[v] != state_b[v]
        for v in state_a
    )