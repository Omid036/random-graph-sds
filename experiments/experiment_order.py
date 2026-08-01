from src.graph import make_graph_instance
from src.local_rules import threshold_rule
from src.experiments import experiment_1_fixed_vs_random


def main():

    graph_instance = make_graph_instance(
        n=30,
        p=0.3,
        seed=42
    )

    result = experiment_1_fixed_vs_random(
        graph_instance=graph_instance,
        n_rounds=100,
        local_rule=threshold_rule,
        threshold=0.5
    )

    print(result)


if __name__ == "__main__":
    main()