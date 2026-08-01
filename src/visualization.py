import matplotlib.pyplot as plt


def plot_cycle_length_vs_p(results):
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


def plot_transient_length_vs_p(results):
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