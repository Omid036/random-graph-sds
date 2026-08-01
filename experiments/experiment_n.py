from src.graph import make_graph_instance
from src.local_rules import threshold_rule
from src.states import make_random_initial_state
from src.sds import SDS
from src.dynamics import run_sds
from src.attractors import find_cycle


def main():

    n_values = [10, 20, 30, 40, 50]

    p = 0.3
    n_rounds = 100
    seed = 42

    results = []

    for n in n_values:

        graph_instance = make_graph_instance(
            n,
            p,
            seed
        )

        g = graph_instance.graph

        init = make_random_initial_state(
            g,
            seed
        )

        sds = SDS(
            g,
            threshold_rule,
            update_order="random",
            seed=seed,
            threshold=0.5
        )

        history = run_sds(
            sds,
            init,
            n_rounds
        )

        cycle = find_cycle(history)

        results.append({
            "n": n,
            "cycle_length":
                cycle["cycle_length"]
                if cycle else None,
            "transient_length":
                cycle["transient_length"]
                if cycle else None
        })

    for result in results:
        print(result)


if __name__ == "__main__":
    main()