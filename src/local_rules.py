def threshold_rule(g, state, v, threshold=0.5):
    """
    Binary threshold update rule.

    The vertex looks at its neighbors and itself.
    If the fraction of active vertices is at least
    the threshold, it becomes 1; otherwise 0.
    """

    vertices = list(g.neighbors(v)) + [v]

    if len(vertices) == 0:
        return state[v]

    active = sum(state[u] for u in vertices)
    fraction_active = active / len(vertices)

    if fraction_active >= threshold:
        return 1

    return 0


def nor_rule(g, state, v):
    """
    NOR local update rule.
    """
    vertices = list(g.neighbors(v)) + [v]

    return int(
        not any(state[u] for u in vertices)
    )


def nand_rule(g, state, v):
    """
    NAND local update rule.
    """
    vertices = list(g.neighbors(v)) + [v]

    return int(
        not all(state[u] for u in vertices)
    )