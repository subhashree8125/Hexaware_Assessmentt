# Hexaware Set 3 - Logistics Network and Delivery Windows

Five separate Python programs for the assignment. They use basic Python and do not need extra packages.

## Programs

- `task1_bst/hub_bst.py` - insert and search hub codes, calculate tree height, compare insertion orders.
- `task2_hashing/parcel_tracking.py` - store parcel tracking details and report a repeated scan at the same hub.
- `task3_graphs/hub_routes.py` - represent 10 hubs as an adjacency list, use BFS for the fewest-hop route and DFS for reachable hubs.
- `task4_sliding_window/delivery_window.py` - find the four-hour period with the highest average parcel count.
- `task5_two_pointers/route_palindrome.py` - check a route string from both ends after ignoring case and separators.

## Run

Open the folder in VS Code and run each Python file separately. No external packages are required.

## Complexity and algorithm choices

| Task | Algorithm | Time complexity | Space complexity |
|---|---|---|---|
| 1 | BST insert/search/height | Average insert/search O(log n), worst O(n); height O(n) | O(n) tree; O(h) recursion |
| 2 | Hash map lookup and scan history | Average O(1) per dictionary operation | O(p + s), parcels and scan records |
| 3 | BFS shortest route and DFS reachability | O(V + E) each | O(V + E) |
| 4 | Fixed-size sliding window | O(n) | O(1) extra space |
| 5 | Two pointers | O(n) | O(n) for cleaned route string |

## Notes and assumptions

- Task 1 reports height in edges: an empty tree has height -1 and a one-node tree has height 0. The sample compares the given insertion order with sorted insertion order.
- Task 2 records scans by parcel and hub. A second scan of the same parcel at the same hub is reported. A scan at another hub is not treated as a same-hub duplicate.
- Task 3 uses directed routes. The adjacency list contains exactly 10 hubs. BFS returns a route with the fewest edges (hops). DFS lists hubs reachable from CHN.
- Task 4 treats each list value as the parcel count for one hour. The sample contains 12 consecutive hours.
- Task 5 treats letters and digits as route characters and ignores spaces, punctuation and separators. Matching is case-insensitive.

Review the examples and make sure the assumptions match your trainer's expectations before submission.
