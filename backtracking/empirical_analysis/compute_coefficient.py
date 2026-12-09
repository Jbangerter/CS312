from math import factorial

from byu_pytest_utils import compute_coefficient


def main():

    # COMMENT AND UNCOMMENT appropriate lines as necessary

    # 4.770573793493596e-07
    # filename = "_greedy_runtimes.json"

    # 2.235716637052985e-06
    filename = "_backtracking_runtimes.json"

    def big_o_time(n, _):
        # FILL THIS IN with your time complexity
        # return n**3
        return factorial(n)
    # Changing these values takes a slice of your runtimes corresponding with the indices

    start = None
    end = None

    compute_coefficient(filename, big_o_time, start, end)


if __name__ == "__main__":
    main()
