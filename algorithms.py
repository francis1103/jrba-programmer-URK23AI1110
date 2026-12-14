"""Algorithms for searching, sorting, duplicate detection, selection, and routing."""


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

