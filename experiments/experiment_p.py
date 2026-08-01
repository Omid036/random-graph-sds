from src.graph import make_graph_instance
from src.local_rules import threshold_rule
from src.experiments import experiment_2_varying_p


def main():

    n = 30

    p_values = [
        0.05,
        0.10,
        0.20,
        0.30,
        0.40,
        0.50,
        0.60,
        0.70,
        0.80,
        0.90
    ]

    n_rounds = 100
    base_seed = 100

    results = experiment_2_varying_p(
        n=n,
        p_values=p_values,
        n_rounds=n_rounds,
        base_seed=base_seed,
        local_rule=threshold_rule,
        threshold=0.5
    )

    for result in results:
        print(result)


if __name__ == "__main__":
    main()