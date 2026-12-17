# Hexaware - Set 2: Insurance Claims Processing

Five simple Python programs for the five assignment tasks. No extra packages are needed.

## Run each program

    python task1_bst/claim_bst.py
    python task2_hashing/duplicate_claims.py
    python task3_graphs/claim_approval_graph.py
    python task4_sliding_window/claim_spikes.py
    python task5_two_pointers/merge_claim_lists.py

## Complexity table

| Task | Technique | Time complexity | Space complexity |
|---|---|---|---|
| 1 | Binary Search Tree | Insert/search average O(log n), worst O(n); traversal O(n) | O(n) |
| 2 | Hash table with chaining | Average O(1), worst O(n) per lookup/insert | O(n) |
| 3 | Directed graph, BFS and DFS | O(V + E) | O(V + E) |
| 4 | Consecutive-run scan | O(n) | O(1) |
| 5 | Two-pointer merge | O(n + m) | O(n + m) for output |

## Assumptions

- Task 1 uses integer claim IDs. Inorder traversal gives ascending order. Duplicate IDs are ignored.
- Task 2 converts policy numbers and incident dates to lowercase and removes whitespace. Matching normalized pairs are grouped. Collisions are handled using bucket lists (chaining).
- Task 3 edges show the next allowed approval stage. BFS finds a shortest path by number of edges. DFS detects loops.
- Task 4 each input number is the claim count for one consecutive day. A busy day means strictly more than 100 claims.
- Task 5 both regional lists must already be sorted in ascending order. The program merges them without sorting again.

Understand and verify the programs yourself before using them as assignment work.
