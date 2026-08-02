from .graph import (
    make_graph_instance,
    random_def_p,
    graph_statistics,
)

from .states import (
    make_random_initial_state,
    hamming_distance,
)

from .sds import SDS
from .dynamics import run_sds
from .attractors import find_cycle

def experiment_1_fixed_vs_random(
    graph_instance,
    n_rounds,
    local_rule,
    threshold=0.5
):
    """
    Compare fixed and random update orders
    on the same graph and initial state.
    """

    g = graph_instance.graph

    init = make_random_initial_state(
        g,
        graph_instance.seed
    )

    sds_fixed = SDS(
        g,
        local_rule,
        update_order="fixed",
        seed=graph_instance.seed,
        threshold=threshold
    )

    sds_random = SDS(
        g,
        local_rule,
        update_order="random",
        seed=graph_instance.seed,
        threshold=threshold
    )

    hist_fixed = run_sds(
        sds_fixed,
        init,
        n_rounds
    )

    hist_random = run_sds(
        sds_random,
        init,
        n_rounds
    )

    cycle_fixed = find_cycle(hist_fixed)
    cycle_random = find_cycle(hist_random)

    return {
        "final_distance": hamming_distance(
            hist_fixed[-1],
            hist_random[-1]
        ),

        "cycle_fixed": cycle_fixed,

        "cycle_random": cycle_random
    }


def experiment_2_varying_p(
    n,
    p_values,
    n_rounds,
    base_seed,
    local_rule,
    threshold=0.5
):
    """
    Study the effect of p in G(n,p).
    """

    graphs = random_def_p(
        n,
        p_values,
        base_seed
    )

    results = []

    for g_inst in graphs:

        g = g_inst.graph

        init = make_random_initial_state(
            g,
            g_inst.seed
        )

        sds = SDS(
            g,
            local_rule,
            update_order="random",
            seed=g_inst.seed,
            threshold=threshold
        )

        hist = run_sds(
            sds,
            init,
            n_rounds
        )

        cycle = find_cycle(hist)

        stats = graph_statistics(g)

        result = {
            "p": g_inst.p,
            **stats
        }

        if cycle is not None:
            result.update({
                "cycle_length": cycle["cycle_length"],
                "transient_length": cycle["transient_length"]
            })
        else:
            result.update({
                "cycle_length": None,
                "transient_length": None
            })

        results.append(result)

    return results


def experiment_3_increasing_rounds(
    graph_instance,
    round_counts,
    local_rule,
    threshold=0.5
):
    """
    Study how the detected dynamics change as
    the simulation length increases.
    """

    g = graph_instance.graph

    init = make_random_initial_state(
        g,
        graph_instance.seed
    )

    results = []

    for n_rounds in round_counts:

        sds = SDS(
            g,
            local_rule,
            update_order="random",
            seed=graph_instance.seed,
            threshold=threshold
        )

        hist = run_sds(
            sds,
            init,
            n_rounds
        )

        cycle = find_cycle(hist)

        results.append({
            "n_rounds": n_rounds,
            "cycle": cycle
        })

    return results

def experiment_4_varying_n(n_values, p, n_rounds, seed, local_rule, threshold=0.5):
    results = []
    for n_value in n_values:
        g_inst = make_graph_instance(n_value, p, seed)
        g = g_inst.graph
        init = make_random_initial_state(g, seed)
        sds = SDS(g, local_rule, update_order="random", seed=seed, threshold=threshold)
        hist = run_sds(sds, init, n_rounds)
        cycle = find_cycle(hist)
        results.append({
            "n": n_value,
            "cycle_length": cycle["cycle_length"] if cycle else None,
            "transient_length": cycle["transient_length"] if cycle else None
        })
    return results