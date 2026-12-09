# Project Report - Backtracking

## Baseline

### Design Experience

I reviewd the fundamentals of a Greedy algorithm especially in the context of this project. Leon, James and I also briefly discussed the provided code to make sure we all understood it.

### Theoretical Analysis - Greedy

#### Time 

```python
def greedy_tour(edges: list[list[float]], timer: Timer) -> list[SolutionStats]:
    n = len(edges)
    stats = []
    n_nodes_expanded = 0
    n_nodes_pruned = 0
    cut_tree = CutTree(n)

    for start_node in range(n):                                 # O(n) - tries each city as start
        if timer.time_out():
            break

        tour = [start_node]
        visited = {start_node}
        current = start_node
        failed = False

        n_nodes_expanded += 1

        while len(tour) < n:                                    # O(n) per start_node -> O(n^2) total
            if timer.time_out():
                break

            best_next = None
            best_dist = math.inf

            for nxt in range(n):                                # O(n) per while loop -> O(n^3) total
                if timer.time_out():
                    break
                if nxt not in visited and edges[current][nxt] < best_dist:  # O(1) set lookup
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
            cut_tree.cut(tour)                                  # O(n) -> O(n^2) total
            continue

        return_cost = edges[tour[-1]][tour[0]]
        if math.isinf(return_cost):
            n_nodes_pruned += 1
            cut_tree.cut(tour)                                  # O(n) -> O(n^2) total
            continue

        cost = score_tour(tour, edges)                          # O(n) -> O(n^2) total
        if stats and cost >= stats[-1].score:
            n_nodes_pruned += 1
            cut_tree.cut(tour)                                  # O(n) -> O(n^2) total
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
```

The outer loop runs once per node O(n), then for each of those a tour of length n is built. For each stageof the loop that builds that tour all n nodes are checked once. After that there are several O(n^2) functions. However, the primary loop wins with **O(n^3)** 

#### Space

```python
def greedy_tour(edges: list[list[float]], timer: Timer) -> list[SolutionStats]:
    n = len(edges)
    stats = []                                                  # O(n^2) - at most n tours, each of length n
    n_nodes_expanded = 0
    n_nodes_pruned = 0
    cut_tree = CutTree(n)                                       # O(n^2) - at most n pruned paths of length <= n

    # Try starting from each city to find greedy tours
    for start_node in range(n):
        if timer.time_out():
            break

        tour = [start_node]                                     # O(n) - stores up to n cities
        visited = {start_node}                                  # O(n) - stores up to n cities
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
```

The main stats array and cut_tree both dominate as they both hold up to n entries of n length for a max space of **O(n)**

### Empirical Data - Greedy
| Size | Reduction | Time (sec) |
| ---- | --------- | ---------- |
| 5    | 0         | 0.000126   |
| 10   | 0         | 0.000537   |
| 15   | 0         | 0.00148    |
| 20   | 0         | 0.00336    |
| 25   | 0         | 0.00652    |
| 30   | 0         | 0.0113     |
| 35   | 0         | 0.0179     |
| 40   | 0         | 0.0243     |
| 45   | 0         | 0.0337     |
| 50   | 0         | 0.0454     |

### Comparison of Theoretical and Empirical Results - Greedy

- Theoretical order of growth: **O(n^3)**
- Empirical order of growth (if different from theoretical): The empirical order was marginally less than O(n^3). I think this was caused by marginal gains in how python was solving for certain values as compared to my estimates. It could also be caused my the test data not being absolute worse case leading to performing better than worse case.

![greedy_emperical.svg](greedy_emperical.svg)

## Core

### Design Experience

James, Leon and I disused the best way to implement backtracking and settled on a simple DFS that steps through each node in the graph until each point has been evaluated. We determined this would result in O((n-1)!) time.

### Theoretical Analysis - Backtracking

#### Time 

```python
def backtracking(edges: list[list[float]], timer: Timer) -> list[SolutionStats]:
    n = len(edges)
    stats = []
    n_nodes_expanded = 1
    n_nodes_pruned = 0
    max_queue_size = 1
    cut_tree = CutTree(n)

    def dfs(tour: list[int], visited: set[int], current_cost: float):  # Called O((n-1)!) times in worst case
        nonlocal n_nodes_expanded, n_nodes_pruned, max_queue_size

        if timer.time_out():
            return

        max_queue_size = max(max_queue_size, len(tour))

        if len(tour) == n:                                      # Base case: reached (n-1)! times
            return_cost = edges[tour[-1]][tour[0]]
            total_cost = current_cost + return_cost

            if math.isinf(total_cost):
                n_nodes_pruned += 1
                cut_tree.cut(tour)                              # O(n) -> O(n!) total
                return

            if stats and total_cost >= stats[-1].score:
                n_nodes_pruned += 1
                cut_tree.cut(tour)                              # O(n) -> O(n!) total
                return

            stats.append(SolutionStats(
                tour=list(tour),                                # O(n) copy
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
        for nxt in range(n):                                    # O(n) per dfs call -> O(n * (n-1)!) = O(n!) total
            if timer.time_out():
                return
            if nxt not in visited:                              # O(1) set lookup
                n_nodes_expanded += 1
                edge_weight = edges[last][nxt]

                if math.isinf(edge_weight):
                    n_nodes_pruned += 1
                    cut_tree.cut(tour + [nxt])                  # O(n)
                    continue

                tour.append(nxt)
                visited.add(nxt)
                dfs(tour, visited, current_cost + edge_weight)  # Recursive call
                visited.remove(nxt)
                tour.pop()

    start_node = 0
    tour = [start_node]
    visited = {start_node}
    dfs(tour, visited, 0.0)                                     # O(n!)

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
```

The time efficency is mostly dependent on the DFS that is conducted in (n-1)! time. This is then compounded by the checks that happen in O(n) for each of those steps in DFS. This leads to a **O(n!)** time.

#### Space

```python
def backtracking(edges: list[list[float]], timer: Timer) -> list[SolutionStats]:
    n = len(edges)
    stats = []                                                  # O(n * k) where k is # of improved solutions (worst-case O(n!))
    n_nodes_expanded = 1
    n_nodes_pruned = 0
    max_queue_size = 1
    cut_tree = CutTree(n)                                       # O((n-1)!) - stores nodes for pruned leaves/paths

    def dfs(tour: list[int], visited: set[int], current_cost: float):  # Call stack depth <= n -> O(n)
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
    tour = [start_node]                                         # O(n) - modified in place
    visited = {start_node}                                      # O(n) - modified in place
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
```

In this case the space needed for the actual algorithm is negligible as values are changed in place giving a space of **O(n)**. However, the stats and cut-tree are both much worse with cut-tree going as high as **O((n-1)!)**

### Empirical Data - Backtracking

| Size | Reduction | Time (sec) |
| ---- | --------- | ---------- |
| 5    | 0         | 0.000294   |
| 6    | 0         | 0.00136    |
| 7    | 0         | 0.00970    |
| 8    | 0         | 0.0891     |
| 9    | 0         | 0.884      |
| 10   | 0         | 9.519      |
| 11   | 0         | 60.306     |
| 12   | 0         | 60.051     |

### Comparison of Theoretical and Empirical Results - Backtracking

- Theoretical order of growth: O(n!)
- Empirical order of growth (if different from theoretical): For all points reachable within the 60 sec max the projected values were achieved. However, case 12 was projected to take 13.5 time longer then that limit and was culled before it could complete. 

![backtracking_emperical.png](backtracking_emperical.png)

### Greedy v Backtracking
![greedy_v_backtracking.svg](greedy_v_backtracking.svg)

As projected by the intersection of n^3 and n! as soon as the number of nodes pases 6 or so N! rapidly outpaces n^3. In fact it grows so fast it makes the growth of N^3 look flat.

### Water Bottle Scenario 

#### Scenario 1

**Algorithm: Backtracking** 

Backtracking is the optimal solution here as it will provide the most efficient solution and will achieve it in a plausible amount of time due to the relatively low n of 8

#### Scenario 2

**Algorithm: Greedy** 

A greedy approach is definitely the right answer as even with the relativly high reduction ratio an n of 100 leads to massive computation time. Additionally, the CFO only needs a valid and not necessarily optimal solution which means some loss in efficiency is excusable.

#### Scenario 3

**Algorithm: BSSF-Backtracking** 

BSSF-Backtracking works best here. The n of 20 would normally be far to large for Backtracking even with BSSF. However, the extremely high reduction rate of 90% means that BSSF will be able to rapidly prune large amounts of the search tree at a time.


## Stretch 1

### Design Experience

In our discussion we realized that converting Backtracking to BSSF would likly be rather easy over all the first part would be to just initialize stats with the greedy tour. The other half would be to add some simple prunning checks in the DFS. 

### Demonstrate BSSF Backtracking Works Better than No-BSSF Backtracking 

As seen in this case with 

Here is a clean, ready-to-paste section for **Demonstrate BSSF Backtracking Works Better than No-BSSF Backtracking** in `backtracking-project-report.md`:

---

### Demonstrate BSSF Backtracking Works Better than No-BSSF Backtracking

To compare the two algorithms, both were run on the same generated graph with a 20-second timeout:

* **Size ($N$):** 20
* **Seed:** 4321
* **Parameters:** `euclidean=True`, `reduction=0.2`, `normal=False`

| Algorithm | Best Score | Time Best Found (sec) | Nodes Expanded (at best) | Nodes Pruned (at best) |
| --- | --- | --- | --- | --- |
| **Backtracking (No BSSF)** | 7.137 | 13.2858 | 2,080,905 | 895,701 |
| **BSSF Backtracking** | 4.004 | 0.0011 | 254 | 9 |

![backtracking_vs_backtracking_bssf.png](backtracking_vs_backtracking_bssf.png)

As seen in the data above BSSF not only found a more optimal solution it was able to do so much faster than traditional Backtracking

### BSSF Backtracking v Backtracking Complexity Differences

The worst case for both BSSF Backtracking and Backtracking is basically the same O(n!) with BSSF technically having a marginally worse run time as it has to run greedy first (O(n)). 

As a result the significant gains seen by BSSF by pruning bad paths are dependent on the graph being analyzed. BSSF approaches the efficiency of standard backtracking if backtracking performs poorly or there are few options to prune.

### Time v Solution Cost
![time_vs_solution0.svg](time_vs_solution.svg)

All four algorithms were run on the same 15-city Euclidean graph (reduction=0, seed=312) with a 30-second timeout.

The performance of the various solvers was largely as expexted with BSSF strongly beating out standard Backtracking. BSSF also started at greedy and was able to quickly improve on it. The most unexpected thing was random beating out standard backtracking. At first I thought this must be a mistake but after running a handful of other seeds it seems that it is not uncommon to see it beat out backtracking.

## Stretch 2

### Design Experience

I discused the SolutionStats metric with James and Leon and the difficulties we would face with using them and Cut tree. We also disused options for plots including Basic Backtracking and BSSF Backtracking across coverage, queue size, nodes expanded, and nodes pruned.

### Cut Tree

CutTree stores each of the pruned partial paths to efficiently track the space that has been dropped while not double counting duplicate entries. Cut() works by marking the endpoint so it isn't counted again then computes the number of dependents pruned and passes that value to the total. 

### Plots
![coverage.png](coverage.png)
BSSF covers 55% of the search space in about 11 seconds, while backtracking covers 5% over nearly 12 seconds. This show how much more efficient BSSF is in pruning over standard.

![queue_size.png](queue_size.png)
We see here that BSSF and Backtracking have the same max stack size. An interesting part of this one is that BSSF dosnt hit that limit until 7 seconds in. I think this is because that is the point at witch it finds its first solution more efficient than greedy.

![nodes_expanded.png](nodes_expanded.png)
![nodes_pruned.png](nodes_pruned.png)

These two graphs on the Nodes Expanded and Nodes Pruned over time show somthing very interesting. They show that BSSF is able to expand fewer nodes while simultaneously pruning about 25% more nodes. This means that especially on much larger graphs the difference will be even more pronounced. 


