"""Algorithms for searching, sorting, duplicate detection, selection, and routing."""

import heapq


def binary_search(sorted_items, target):
    """Return the index of target in an ascending sorted list, or -1 if absent."""
    low = 0
    high = len(sorted_items) - 1

    while low <= high:
        mid = (low + high) // 2
        value = sorted_items[mid]
        if value == target:
            return mid
        if value < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def _merge(left, right, key_func):
    """Merge two sorted lists stably using key_func."""
    merged = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        left_key = key_func(left[i]) if key_func is not None else left[i]
        right_key = key_func(right[j]) if key_func is not None else right[j]
        # Take from left on equality so equal-key elements stay in original order.
        if left_key <= right_key:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    if i < len(left):
        merged.extend(left[i:])
    if j < len(right):
        merged.extend(right[j:])

    return merged


# AI-assisted (Gemini), reviewed and tested by me.
def merge_sort(items, key=None):
    """Return a new ascending sorted list without modifying items (stable)."""
    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left_sorted = merge_sort(items[:mid], key=key)
    right_sorted = merge_sort(items[mid:], key=key)
    return _merge(left_sorted, right_sorted, key)


def find_duplicates(ids):
    """Return each duplicated ID once in ascending alphabetical order."""
    seen = set()
    duplicates = set()

    for item_id in ids:
        if item_id in seen:
            duplicates.add(item_id)
        else:
            seen.add(item_id)

    return sorted(duplicates)


def top_k_heaviest(parcels, k):
    """Return the k heaviest parcel IDs, breaking weight ties by smaller ID."""
    if k <= 0 or not parcels:
        return []

    ranked = sorted(parcels, key=lambda parcel: (-parcel[1], parcel[0]))
    return [parcel_id for parcel_id, _weight in ranked[:k]]


def build_graph(rows):
    """Build an undirected weighted graph dictionary from (town_a, town_b, km) tuples."""
    graph = {}
    for town_a, town_b, km in rows:
        graph.setdefault(town_a, {})[town_b] = km
        graph.setdefault(town_b, {})[town_a] = km
    return graph


# AI-assisted (Gemini), reviewed and tested by me.
def shortest_route(graph, start, end):
    """Find the shortest route between start and end using Dijkstra's algorithm."""
    if start not in graph:
        raise ValueError(f"Unknown town: {start}")
    if end not in graph:
        raise ValueError(f"Unknown town: {end}")
    if start == end:
        return (0, [start])

    distances = {start: 0}
    previous = {}
    heap = [(0, start)]

    while heap:
        current_km, town = heapq.heappop(heap)
        if current_km > distances.get(town, float("inf")):
            continue
        if town == end:
            break

        for neighbor, edge_km in graph.get(town, {}).items():
            new_km = current_km + edge_km
            if new_km < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_km
                previous[neighbor] = town
                heapq.heappush(heap, (new_km, neighbor))

    if end not in distances:
        return (None, [])

    route = []
    node = end
    while node is not None:
        route.append(node)
        node = previous.get(node)
    route.reverse()
    return (distances[end], route)


