# Hexaware Day 2 - Problem Solving and Data Structures II

This folder contains five separate Python programs based on the assignment brief.

## Requirements

- Python 3.8 or later
- No third-party packages are required

## How to run

Open a terminal in this folder and run each file separately:

```bash
python task1_binary_search_tree/bst.py
python task2_hashing/hashing.py
python task3_graphs/graph_dependencies.py
python task4_sliding_window/sliding_window.py
python task5_two_pointers/two_pointers.py
```

On Windows, `py` can be used instead of `python` if that is how Python is configured.

## Task summary

| Task | Technique | Purpose |
|---|---|---|
| 1 | Binary Search Tree | Insert/search 15 categories and print three traversals |
| 2 | Separate chaining and dictionary | Demonstrate collision and compare 100,000 SKU lookups |
| 3 | Graph, BFS/Kahn and DFS | Produce deployment orders and detect a cycle |
| 4 | Fixed-size sliding window | Find the busiest continuous 180-minute period |
| 5 | Two pointers | Find unique pairs in a sorted list that match the target |

## Important notes before submission

1. Task 2 lookup times depend on the computer, Python version and system load. Run it on the machine used for your assignment and report the output you actually receive.
2. Task 4 uses reproducible synthetic sample traffic because no real 1,440-minute input dataset was supplied. Replace `create_sample_traffic()` with the supplied traffic data if Hexaware provided a dataset.
3. In Task 3, an edge `A -> B` is defined as "deploy A before B". This makes the sample sequence explicit. If your trainer intended arrows to mean "A depends on B", reverse the edge interpretation.
4. Read and understand the implementation before explaining or submitting it. Be prepared to explain the input, algorithm, output and complexity of each task.

## Complexity overview

| Task | Main operation | Time complexity |
|---|---|---|
| BST | Insert/search | Average O(log n), worst O(n) per operation |
| BST | Three traversals | O(n) each |
| Chained hash table | Insert/lookup | Average O(1), worst O(n) |
| Python dictionary | Lookup | Average O(1) |
| Graph | BFS/DFS topological ordering | O(V + E) |
| Sliding window | Scan all minute readings | O(n) |
| Two pointers | Find pairs | O(n + k), where k is the number of returned pairs |

Here, `n` is the number of items, `V` is the number of graph vertices, `E` is the number of graph edges, and `k` is the number of matching pairs.
