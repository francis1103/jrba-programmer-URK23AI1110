# Algorithm Complexity Analysis

| Function | Time Complexity | Space Complexity | Explanation |
| :--- | :--- | :--- | :--- |
| `binary_search` | $O(\log n)$ | $O(1)$ | Halves the search range on every iteration using constant index variables. |
| `merge_sort` | $O(n \log n)$ | $O(n)$ | Splits the list into $\log n$ levels and allocates new lists during merging. |
| `find_duplicates` | $O(n + d \log d)$ | $O(n)$ | Detects duplicates in a single $O(n)$ pass using sets, then sorts the $d$ unique duplicates. |
| `top_k_heaviest` | $O(n \log n)$ | $O(n)$ | Sorts all $n$ `(parcel_id, weight_kg)` tuples by descending weight and ascending ID, then takes `k`. |
| `shortest_route` | $O((V + E) \log V)$ | $O(V)$ | Runs Dijkstra's algorithm with a binary min-heap (`heapq`) over $V$ towns and $E$ road segments. |
