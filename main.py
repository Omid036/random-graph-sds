import os
import json
import csv

from src.graph import make_graph_instance
from src.local_rules import threshold_rule

from src.experiments import (
    experiment_1_fixed_vs_random,
    experiment_2_varying_p,
    experiment_3_increasing_rounds,
)

from src.visualization import (
    plot_cycle_length_vs_p,
    plot_transient_length_vs_p,
)

# ============================================================
# PROJECT CONFIGURATION
# ============================================================

DEFAULT_N = 30
DEFAULT_P = 0.30
DEFAULT_THRESHOLD = 0.50
DEFAULT_ROUNDS = 100
DEFAULT_SEED = 42

P_VALUES = [
    0.05,
    0.10,
    0.20,
    0.30,
    0.40,
    0.50,
    0.60,
    0.70,
    0.80,
    0.90,
]

N_VALUES = [
    10,
    20,
    30,
    40,
    50,
]

ROUND_COUNTS = [
    10,
    25,
    50,
    100,
    250,
    500,
]


# ============================================================
# DIRECTORIES
# ============================================================

RESULTS_DIR = "results"
DATA_DIR = os.path.join(RESULTS_DIR, "data")
FIGURES_DIR = os.path.join(RESULTS_DIR, "figures")


def create_directories():
    """
    Create folders for experiment results and figures.
    """

    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(FIGURES_DIR, exist_ok=True)


# ============================================================
# UTILITY FUNCTIONS
# ============================================================

def print_header():
    """
    Print the project title.
    """

    print()
    print("=" * 65)
    print("   SEQUENTIAL DYNAMICAL SYSTEMS")
    print("   ON ERDOS-RENYI RANDOM GRAPHS")
    print("=" * 65)
    print()


def print_experiment_header(title):
    """
    Print a formatted experiment title.
    """

    print()
    print("-" * 65)
    print(title)
    print("-" * 65)


def save_json(data, filename):
    """
    Save experiment results as JSON.
    """

    path = os.path.join(DATA_DIR, filename)

    with open(path, "w") as file:
        json.dump(
            data,
            file,
            indent=4,
            default=str
        )

    print(f"\nResults saved to: {path}")


def save_csv(data, filename):
    """
    Save a list of dictionaries as CSV.
    """

    if not data:
        return

    path = os.path.join(DATA_DIR, filename)

    keys = data[0].keys()

    with open(
        path,
        "w",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=keys
        )

        writer.writeheader()
        writer.writerows(data)

    print(f"\nResults saved to: {path}")


def print_results(results):
    """
    Print a list of experiment results.
    """

    for result in results:
        print(result)


# ============================================================
# EXPERIMENT 1
# FIXED VS RANDOM UPDATE ORDER
# ============================================================

def run_experiment_order():
    """
    Compare fixed and random update orders
    on the same graph and initial state.
    """

    print_experiment_header(
        "EXPERIMENT 1: FIXED VS RANDOM UPDATE ORDER"
    )

    print(f"Number of vertices : {DEFAULT_N}")
    print(f"Edge probability   : {DEFAULT_P}")
    print(f"Rounds             : {DEFAULT_ROUNDS}")
    print(f"Threshold          : {DEFAULT_THRESHOLD}")
    print(f"Seed               : {DEFAULT_SEED}")

    graph_instance = make_graph_instance(
        n=DEFAULT_N,
        p=DEFAULT_P,
        seed=DEFAULT_SEED
    )

    result = experiment_1_fixed_vs_random(
        graph_instance=graph_instance,
        n_rounds=DEFAULT_ROUNDS,
        local_rule=threshold_rule,
        threshold=DEFAULT_THRESHOLD
    )

    print("\nResults:")
    print("-" * 40)

    print(
        "Final Hamming distance:",
        result["final_distance"]
    )

    print("\nFixed-order cycle:")

    if result["cycle_fixed"] is not None:
        print(
            "  Transient length:",
            result["cycle_fixed"]["transient_length"]
        )

        print(
            "  Cycle length:",
            result["cycle_fixed"]["cycle_length"]
        )

    else:
        print("  No cycle detected.")

    print("\nRandom-order cycle:")

    if result["cycle_random"] is not None:
        print(
            "  Transient length:",
            result["cycle_random"]["transient_length"]
        )

        print(
            "  Cycle length:",
            result["cycle_random"]["cycle_length"]
        )

    else:
        print("  No cycle detected.")

    save_json(
        result,
        "experiment_order.json"
    )

    return result


# ============================================================
# EXPERIMENT 2
# VARYING p
# ============================================================

def run_experiment_p():
    """
    Study how the Erdős–Rényi parameter p
    affects SDS dynamics.
    """

    print_experiment_header(
        "EXPERIMENT 2: VARYING p"
    )

    print(f"Number of vertices : {DEFAULT_N}")
    print(f"Rounds             : {DEFAULT_ROUNDS}")
    print(f"Threshold          : {DEFAULT_THRESHOLD}")
    print(f"Seed               : {DEFAULT_SEED}")

    print("\np values:")

    for p in P_VALUES:
        print(f"  {p}")

    results = experiment_2_varying_p(
        n=DEFAULT_N,
        p_values=P_VALUES,
        n_rounds=DEFAULT_ROUNDS,
        base_seed=DEFAULT_SEED,
        local_rule=threshold_rule,
        threshold=DEFAULT_THRESHOLD
    )

    print("\nResults:")
    print("-" * 65)

    for result in results:

        print(
            f"p={result['p']:.2f} | "
            f"nodes={result['n_nodes']} | "
            f"edges={result['n_edges']} | "
            f"avg_degree={result['average_degree']:.2f} | "
            f"transient={result['transient_length']} | "
            f"cycle={result['cycle_length']}"
        )

    save_json(
        results,
        "experiment_p.json"
    )

    save_csv(
        results,
        "experiment_p.csv"
    )

    # Create plots
    try:
        plot_cycle_length_vs_p(results)

        plot_transient_length_vs_p(results)

    except Exception as error:
        print(
            "\nCould not create plots:",
            error
        )

    return results


# ============================================================
# EXPERIMENT 3
# INCREASING NUMBER OF ROUNDS
# ============================================================

def run_experiment_rounds():
    """
    Study the detected dynamics as the
    simulation length increases.
    """

    print_experiment_header(
        "EXPERIMENT 3: INCREASING NUMBER OF ROUNDS"
    )

    graph_instance = make_graph_instance(
        n=DEFAULT_N,
        p=DEFAULT_P,
        seed=DEFAULT_SEED
    )

    print(f"Number of vertices : {DEFAULT_N}")
    print(f"Edge probability   : {DEFAULT_P}")
    print(f"Threshold          : {DEFAULT_THRESHOLD}")
    print(f"Seed               : {DEFAULT_SEED}")

    print("\nRound counts:")

    for rounds in ROUND_COUNTS:
        print(f"  {rounds}")

    results = experiment_3_increasing_rounds(
        graph_instance=graph_instance,
        round_counts=ROUND_COUNTS,
        local_rule=threshold_rule,
        threshold=DEFAULT_THRESHOLD
    )

    print("\nResults:")
    print("-" * 65)

    for result in results:

        cycle = result["cycle"]

        if cycle is None:

            print(
                f"rounds={result['n_rounds']} | "
                f"no cycle detected"
            )

        else:

            print(
                f"rounds={result['n_rounds']} | "
                f"transient={cycle['transient_length']} | "
                f"cycle={cycle['cycle_length']}"
            )

    save_json(
        results,
        "experiment_rounds.json"
    )

    return results


# ============================================================
# RUN ALL EXPERIMENTS
# ============================================================

def run_all_experiments():
    """
    Run all experiments sequentially.
    """

    print_header()

    print("Running all experiments...")

    order_results = run_experiment_order()

    p_results = run_experiment_p()

    round_results = run_experiment_rounds()

    print()
    print("=" * 65)
    print("ALL EXPERIMENTS COMPLETED")
    print("=" * 65)

    return {
        "order": order_results,
        "p": p_results,
        "rounds": round_results
    }


# ============================================================
# MENU
# ============================================================

def show_menu():
    """
    Display the main project menu.
    """

    print()
    print("=" * 65)
    print("MAIN MENU")
    print("=" * 65)

    print("1. Fixed vs Random Update Order")
    print("2. Vary Erdős–Rényi p")
    print("3. Increase Number of Rounds")
    print("4. Run All Experiments")
    print("5. Exit")

    print("=" * 65)


def main():
    """
    Main entry point of the project.
    """

    create_directories()

    print_header()

    while True:

        show_menu()

        choice = input(
            "\nChoose an option (1-5): "
        ).strip()

        if choice == "1":

            run_experiment_order()

        elif choice == "2":

            run_experiment_p()

        elif choice == "3":

            run_experiment_rounds()

        elif choice == "4":

            run_all_experiments()

        elif choice == "5":

            print("\nExiting project.")
            print("Goodbye!")
            break

        else:

            print(
                "\nInvalid choice. "
                "Please enter a number from 1 to 5."
            )


# ============================================================
# PROGRAM ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()