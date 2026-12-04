"""
Advent of Code 2026 – Dag 01
https://adventofcode.com/2026/day/1

Bruk:
    python3 day01/solution.py            # kjører på input.txt
    python3 day01/solution.py example    # kjører på example.txt
"""

import heapq
import math
import sys
from pathlib import Path

HERE = Path(__file__).parent


def read_input(name: str):
    """Leser en fil som ligger i samme mappe som dette skriptet."""
    return [int(x) for x in (HERE / name).read_text().split()]


def count_ids(ids):
    """Returnerer en dict: ID -> antall forekomster."""
    counts = {}

    for item_id in ids:
        counts[item_id] = counts.get(item_id, 0) + 1

    return counts


def solve(counts, pick, num) -> int:
    """Plukk ut tre ID-er med pick og gang dem sammen."""
    keys = pick(num, counts, key=counts.get)
    res = math.prod(keys)

    return res


def main() -> None:
    filename = "example.txt" if "example" in sys.argv[1:] else "input.txt"
    print(f"Input: {filename}")
    counts = count_ids(read_input(filename))
    print("Del 1:", solve(counts, pick=heapq.nlargest, num=3))
    print("Del 2:", solve(counts, pick=heapq.nsmallest, num=3))


if __name__ == "__main__":
    main()
