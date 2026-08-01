from .states import copy_state


def run_sds(sds, initial_state, n_rounds):
    """
    Run the SDS for a specified number of rounds.

    Returns the complete history including x_0.
    """

    history = [copy_state(initial_state)]

    current = copy_state(initial_state)

    for _ in range(n_rounds):
        current = sds.step(current)
        history.append(copy_state(current))

    return history