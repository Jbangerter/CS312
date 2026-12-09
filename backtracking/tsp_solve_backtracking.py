import math
import random

from utils import Tour, SolutionStats, Timer, score_tour, Solver
from cuttree import CutTree


def random_tour(edges: list[list[float]], timer: Timer) -> list[SolutionStats]:
    stats = []
    n_nodes_expanded = 0
    n_nodes_pruned = 0
    cut_tree = CutTree(len(edges))

    while True:
        if timer.time_out():
            return stats

        tour = random.sample(list(range(len(edges))), len(edges))
        n_nodes_expanded += 1

        cost = score_tour(tour, edges)
        if math.isinf(cost):
            n_nodes_pruned += 1
            cut_tree.cut(tour)
            continue

        if stats and cost > stats[-1].score:
            n_nodes_pruned += 1
            cut_tree.cut(tour)
            continue

        stats.append(SolutionStats(
            tour=tour,
            score=cost,
            time=timer.time(),
            max_queue_size=1,
            n_nodes_expanded=n_nodes_expanded,
            n_nodes_pruned=n_nodes_pruned,
            n_leaves_covered=cut_tree.n_leaves_cut(),
            fraction_leaves_covered=cut_tree.fraction_leaves_covered()
        ))

    if not stats:
        return [SolutionStats(
            [],
            math.inf,
            timer.time(),
            1,
            n_nodes_expanded,
            n_nodes_pruned,
            cut_tree.n_leaves_cut(),
            cut_tree.fraction_leaves_covered()
        )]


def greedy_tour(edges: list[list[float]], timer: Timer) -> list[SolutionStats]:
    n = len(edges)
    stats = []
    n_nodes_expanded = 0
    n_nodes_pruned = 0
    cut_tree = CutTree(n)

    # Try starting from each city to find greedy tours
    for start_node in range(n):
        if timer.time_out():
            break

        tour = [start_node]
        visited = {start_node}
        current = start_node
        failed = False

        n_nodes_expanded += 1

        while len(tour) < n:
            if timer.time_out():
                break

            best_next = None
            best_dist = math.inf

            for nxt in range(n):
                if timer.time_out():
                    break
                if nxt not in visited and edges[current][nxt] < best_dist:
                    best_dist = edges[current][nxt]
                    best_next = nxt

            if timer.time_out():
                break

            if best_next is None or math.isinf(best_dist):
                failed = True
                break

            visited.add(best_next)
            tour.append(best_next)
            current = best_next
            n_nodes_expanded += 1

        if timer.time_out():
            break

        if failed:
            n_nodes_pruned += 1
            cut_tree.cut(tour)
            continue

        return_cost = edges[tour[-1]][tour[0]]
        if math.isinf(return_cost):
            n_nodes_pruned += 1
            cut_tree.cut(tour)
            continue

        cost = score_tour(tour, edges)
        if stats and cost >= stats[-1].score:
            n_nodes_pruned += 1
            cut_tree.cut(tour)
            continue

        stats.append(SolutionStats(
            tour=tour,
            score=cost,
            time=timer.time(),
            max_queue_size=1,
            n_nodes_expanded=n_nodes_expanded,
            n_nodes_pruned=n_nodes_pruned,
            n_leaves_covered=cut_tree.n_leaves_cut(),
            fraction_leaves_covered=cut_tree.fraction_leaves_covered()
        ))

    if not stats:
        return [SolutionStats(
            [],
            math.inf,
            timer.time(),
            1,
            n_nodes_expanded,
            n_nodes_pruned,
            cut_tree.n_leaves_cut(),
            cut_tree.fraction_leaves_covered()
        )]

    return stats


def backtracking(edges: list[list[float]], timer: Timer) -> list[SolutionStats]:
    n = len(edges)
    stats = []
    n_nodes_expanded = 1
    n_nodes_pruned = 0
    max_queue_size = 1
    cut_tree = CutTree(n)

    def dfs(tour: list[int], visited: set[int], current_cost: float):
        nonlocal n_nodes_expanded, n_nodes_pruned, max_queue_size

        if timer.time_out():
            return

        max_queue_size = max(max_queue_size, len(tour))

        if len(tour) == n:
            return_cost = edges[tour[-1]][tour[0]]
            total_cost = current_cost + return_cost

            if math.isinf(total_cost):
                n_nodes_pruned += 1
                cut_tree.cut(tour)
                return

            if stats and total_cost >= stats[-1].score:
                n_nodes_pruned += 1
                cut_tree.cut(tour)
                return

            stats.append(SolutionStats(
                tour=list(tour),
                score=total_cost,
                time=timer.time(),
                max_queue_size=max_queue_size,
                n_nodes_expanded=n_nodes_expanded,
                n_nodes_pruned=n_nodes_pruned,
                n_leaves_covered=cut_tree.n_leaves_cut(),
                fraction_leaves_covered=cut_tree.fraction_leaves_covered()
            ))
            return

        last = tour[-1]
        for nxt in range(n):
            if timer.time_out():
                return
            if nxt not in visited:
                n_nodes_expanded += 1
                edge_weight = edges[last][nxt]

                if math.isinf(edge_weight):
                    n_nodes_pruned += 1
                    cut_tree.cut(tour + [nxt])
                    continue

                tour.append(nxt)
                visited.add(nxt)
                dfs(tour, visited, current_cost + edge_weight)
                visited.remove(nxt)
                tour.pop()

    start_node = 0
    tour = [start_node]
    visited = {start_node}
    dfs(tour, visited, 0.0)

    if not stats:
        return [SolutionStats(
            [],
            math.inf,
            timer.time(),
            max_queue_size,
            n_nodes_expanded,
            n_nodes_pruned,
            cut_tree.n_leaves_cut(),
            cut_tree.fraction_leaves_covered()
        )]

    return stats


def backtracking_bssf(edges: list[list[float]], timer: Timer) -> list[SolutionStats]:
    n = len(edges)
    stats =  greedy_tour(edges, timer)
    n_nodes_expanded = 1
    n_nodes_pruned = 0
    max_queue_size = 1
    cut_tree = CutTree(n)

    def dfs(tour: list[int], visited: set[int], current_cost: float):
        nonlocal n_nodes_expanded, n_nodes_pruned, max_queue_size

        if timer.time_out():
            return

        max_queue_size = max(max_queue_size, len(tour))

        if len(tour) == n:
            return_cost = edges[tour[-1]][tour[0]]
            total_cost = current_cost + return_cost

            if math.isinf(total_cost):
                n_nodes_pruned += 1
                cut_tree.cut(tour)
                return

            if stats and total_cost >= stats[-1].score:
                n_nodes_pruned += 1
                cut_tree.cut(tour)
                return

            stats.append(SolutionStats(
                tour=list(tour),
                score=total_cost,
                time=timer.time(),
                max_queue_size=max_queue_size,
                n_nodes_expanded=n_nodes_expanded,
                n_nodes_pruned=n_nodes_pruned,
                n_leaves_covered=cut_tree.n_leaves_cut(),
                fraction_leaves_covered=cut_tree.fraction_leaves_covered()
            ))
            return

        last = tour[-1]
        for nxt in range(n):
            if timer.time_out():
                return
            if nxt not in visited:
                n_nodes_expanded += 1
                edge_weight = edges[last][nxt]

                if math.isinf(edge_weight):
                    n_nodes_pruned += 1
                    cut_tree.cut(tour + [nxt])
                    continue

                new_cost = current_cost + edge_weight

                if stats and new_cost >= stats[-1].score:
                    n_nodes_pruned += 1
                    cut_tree.cut(tour + [nxt])
                    continue

                tour.append(nxt)
                visited.add(nxt)
                dfs(tour, visited, new_cost)
                visited.remove(nxt)
                tour.pop()

    start_node = 0
    tour = [start_node]
    visited = {start_node}
    dfs(tour, visited, 0.0)

    if not stats:
        return [SolutionStats(
            [],
            math.inf,
            timer.time(),
            max_queue_size,
            n_nodes_expanded,
            n_nodes_pruned,
            cut_tree.n_leaves_cut(),
            cut_tree.fraction_leaves_covered()
        )]

    return stats

