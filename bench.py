"""Benchmark comparing list scan, binary search, and set membership lookup."""

import random
import time

from algorithms import binary_search


def run_benchmark():
    """Measure lookup times for list, binary_search, and set across sizes."""
    sizes = [1_000, 10_000, 100_000, 1_000_000]
    lookups = 500
    rng = random.Random(42)

    print(f"Lookup benchmark ({lookups} random targets per n)")
    print("-" * 68)
    print(f"{'n':>10} | {'list (s)':>14} | {'binary_search (s)':>17} | {'set (s)':>14}")
    print("-" * 68)

    for n in sizes:
        items_list = list(range(n))
        items_set = set(items_list)
        targets = [rng.randrange(n) for _ in range(lookups)]

        start = time.perf_counter()
        for target in targets:
            _ = target in items_list
        list_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            binary_search(items_list, target)
        bs_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            _ = target in items_set
        set_time = time.perf_counter() - start

        print(f"{n:>10,} | {list_time:>14.6f} | {bs_time:>17.6f} | {set_time:>14.6f}")

    print("-" * 68)
    print("Note: list lookup scales ~O(n), binary_search scales ~O(log n), set lookup is ~O(1) avg.")


if __name__ == "__main__":
    run_benchmark()
