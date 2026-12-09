import json
from math import factorial

import matplotlib.pyplot as plt


def main():

    # COMMENT AND UNCOMMENT appropriate lines as necessary

    # 4.770573793493596e-07
    # filename = "_greedy_runtimes.json"

    # 2.235716637052985e-06
    filename = "_backtracking_runtimes.json"

    with open(filename, "r") as f:
        runtimes = json.load(f)

    # FILL THIS IN with your time complexity
    def big_o_time(n, _):
        # return n**3
        return factorial(n)

    # FILL THIS IN from result using compute_coefficient
    # coeff = 4.770573793493596e-07
    coeff = 1.89731697492227e-06

    NN, times = zip(*runtimes)
    nn = [n[0] for n in NN]

    # Plot empirical values
    fig = plt.figure()
    plt.scatter(nn, times, marker="o")
    predicted_runtime = [coeff * big_o_time(*n) for n, _ in runtimes]

    # Plot theoretical fit
    plt.plot(nn, predicted_runtime, c="k", ls=":", lw=2, alpha=0.5)

    # Update title, legend, and axis labels as needed
    # plt.legend(["Observed", "Theoretical O(n^3)"])
    # plt.xlabel("n")
    # plt.ylabel("Runtime (sec)")
    # plt.title("Time for Greedy TSP")
    #
    # fig.show()
    # fig.savefig("greedy_emperical.svg")

    plt.legend(["Observed", "Theoretical O(n!)"])
    plt.xlabel("n")
    plt.ylabel("Runtime (sec)")
    plt.title("Time for Backtracking TSP")

    fig.show()
    fig.savefig("backtracking_emperical.png")


if __name__ == "__main__":
    main()
