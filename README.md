# SC2001 Algorithms Lab Work

Coursework for SC2001 (Algorithm Design & Analysis), NTU. Three self-contained pieces:

| File | Topic |
|------|-------|
| `SC2001_Lab_Project_1.py` | Hybrid MergeSort + InsertionSort: comparisons and timing analysis |
| `Lab_2.ipynb` | Dijkstra's algorithm: adjacency matrix vs adjacency list, theoretical vs empirical runtime |
| `knapsack_3A_3B.py` | Unbounded knapsack solved with bottom-up dynamic programming |

## Setup

Python 3.9+ is required.

```bash
pip install numpy pandas matplotlib networkx jupyter
```

## 1. Hybrid MergeSort + InsertionSort

Implements MergeSort that switches to InsertionSort once a subarray has size `<= S`, and compares it against standard MergeSort.

- Counts key comparisons and measures CPU time over random arrays
- Part (c.i): comparisons vs input size `n` at a fixed `S`, with a fitted O(n log n) curve
- Part (c.ii): comparisons vs threshold `S` at a fixed `n`
- Part (c.iii): best `S` for each `n`
- Part (d): hybrid (best `S`) vs standard MergeSort on a large input

```bash
python SC2001_Lab_Project_1.py
```

Options (defaults in brackets):

```
--n_values   input sizes for c.i / c.iii   [1000 10000 50000 100000]
--S_values   thresholds to test            [4 8 12 16 24 32 48 64]
--trials     runs averaged per setting     [5]
--fixed_S    S used in c.i                 [16]
--fixed_n    n used in c.ii                [50000]
--n_large    n used in part (d)            [100000]
--seed       random seed                   [42]
--outdir     output folder                 [output]
```

The defaults take a while. For a quick test:

```bash
python SC2001_Lab_Project_1.py --trials 2 --n_values 1000 5000 10000 --n_large 10000 --fixed_n 5000
```

Results (CSVs and PNG plots) are written to the output folder.

## 2. Dijkstra's Algorithm (`Lab_2.ipynb`)

Open with `jupyter notebook Lab_2.ipynb` and run all cells.

- **Demo:** a small `Graph` class that runs Dijkstra on a predefined weighted graph, prints distances and paths, and plots the shortest-path tree
- **Part A:** adjacency matrix + priority queue, theoretical O(V^2) vs empirical runtime on dense graphs
- **Part B:** adjacency list + heap, theoretical O((V + E) log V) vs empirical runtime on sparse graphs
- **Part C:** the two implementations compared on the same plot

Graphs are generated with a fixed seed (2001), so results are reproducible apart from machine-dependent timings.

## 3. Unbounded Knapsack (`knapsack_3A_3B.py`)

Bottom-up DP table for the unbounded knapsack problem (items can be used any number of times). Prints the full table and the maximum profit for both question parts.

```bash
python knapsack_3A_3B.py
```

| Part | Weights | Profits | Capacity | Max profit |
|------|---------|---------|----------|------------|
| A | 4, 6, 8 | 7, 6, 9 | 14 | 21 |
| B | 5, 6, 8 | 7, 6, 9 | 14 | 16 |

## Notes

Timing results depend on your machine. Comparison counts are the more stable measure.
