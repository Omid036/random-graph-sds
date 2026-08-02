import matplotlib.pyplot as plt
import networkx as nx
import numpy as np


def plot_cycle_length_vs_p(results, save_path=None):
    """
    Plot p against cycle length.
    """

    p_values = [
        r["p"]
        for r in results
        if r["cycle_length"] is not None
    ]

    cycle_lengths = [
        r["cycle_length"]
        for r in results
        if r["cycle_length"] is not None
    ]

    plt.figure()

    plt.plot(
        p_values,
        cycle_lengths,
        marker="o"
    )

    plt.xlabel("p")
    plt.ylabel("Cycle length")
    plt.title("Cycle Length vs p")

    plt.grid(True)
    plt.show()

    plt.grid(True)
    if save_path:
        plt.savefig(save_path, dpi=120, bbox_inches="tight")   # <-- خط جدید
    plt.show()


def plot_transient_length_vs_p(results, save_path=None):
    """
    Plot p against transient length.
    """

    p_values = [
        r["p"]
        for r in results
        if r["transient_length"] is not None
    ]

    transient_lengths = [
        r["transient_length"]
        for r in results
        if r["transient_length"] is not None
    ]

    plt.figure()

    plt.plot(
        p_values,
        transient_lengths,
        marker="o"
    )

    plt.xlabel("p")
    plt.ylabel("Transient length")
    plt.title("Transient Length vs p")

    plt.grid(True)
    plt.show()

    plt.grid(True)
    if save_path:
        plt.savefig(save_path, dpi=120, bbox_inches="tight")   # <-- خط جدید
    plt.show()

def plot_graph(graph, state=None, title="Graph", save_path=None):

    pos = nx.spring_layout(graph, seed=1)

    if state is not None:
        colors = ["#DD8452" if state[v] == 1 else "#4C72B0" for v in graph.nodes()]
    else:
        colors = "#4C72B0"

    plt.figure(figsize=(6, 5))
    nx.draw(graph, pos, with_labels=True, node_color=colors, node_size=350)
    plt.title(title)
    plt.show()

    plt.grid(True)
    if save_path:
        plt.savefig(save_path, dpi=120, bbox_inches="tight")   # <-- خط جدید
    plt.show()

def plot_experiment_1(result, save_path=None):
    fixed = result["cycle_fixed"]
    random_ = result["cycle_random"]

    labels = ["transient_length", "cycle_length"]
    fixed_vals = [fixed["transient_length"], fixed["cycle_length"]]
    random_vals = [random_["transient_length"], random_["cycle_length"]]

    x = np.arange(len(labels))
    plt.figure(figsize=(7, 4))
    plt.bar(x - 0.2, fixed_vals, 0.4, label="fixed order")
    plt.bar(x + 0.2, random_vals, 0.4, label="random order")
    plt.xticks(x, labels)
    plt.title(f"Fixed vs Random (Hamming distance = {result['final_distance']})")
    plt.legend()
    plt.show()

    plt.grid(True)
    if save_path:
        plt.savefig(save_path, dpi=120, bbox_inches="tight")   # <-- خط جدید
    plt.show()

def plot_experiment_3(results, save_path=None):
    rounds = [r["n_rounds"] for r in results]
    transient = [r["cycle"]["transient_length"] if r["cycle"] else None for r in results]
    cycle_len = [r["cycle"]["cycle_length"] if r["cycle"] else None for r in results]

    plt.figure(figsize=(7, 4))
    plt.plot(rounds, transient, "o-", label="transient length")
    plt.plot(rounds, cycle_len, "o-", label="cycle length")
    plt.xlabel("n_rounds")
    plt.ylabel("length")
    plt.title("Transient/Cycle length vs simulation rounds")
    plt.legend()
    plt.show()

    plt.grid(True)
    if save_path:
        plt.savefig(save_path, dpi=120, bbox_inches="tight")   # <-- خط جدید
    plt.show()

def plot_experiment_4(results, save_path=None):
    ns = [r["n"] for r in results]
    transient = [r["transient_length"] for r in results]
    cycle_len = [r["cycle_length"] for r in results]

    plt.figure(figsize=(7, 4))
    plt.plot(ns, transient, "o-", label="transient length")
    plt.plot(ns, cycle_len, "o-", label="cycle length")
    plt.xlabel("n")
    plt.ylabel("length")
    plt.title("Transient/Cycle length vs graph size n")
    plt.legend()
    plt.show()

    plt.grid(True)
    if save_path:
        plt.savefig(save_path, dpi=120, bbox_inches="tight")   # <-- خط جدید
    plt.show()

def plot_orbit_heatmap(history, save_path=None):
    nodes = sorted(history[0].keys())
    matrix = np.array([[state[v] for v in nodes] for state in history])

    plt.figure(figsize=(9, max(3, 0.25 * len(history))))
    plt.imshow(matrix, aspect="auto", cmap="coolwarm", vmin=0, vmax=1)
    plt.xlabel("vertex")
    plt.ylabel("time step")
    plt.title("Orbit over time (blue=0, red=1)")
    plt.colorbar(label="state", ticks=[0, 1])
    plt.show()

    plt.grid(True)
    if save_path:
        plt.savefig(save_path, dpi=120, bbox_inches="tight")   # <-- خط جدید
    plt.show()