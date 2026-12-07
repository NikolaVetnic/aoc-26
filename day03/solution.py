"""
Advent of Code 2026 – Dag 03: Foggy Forest
https://adventofcode.com/2026/day/3

Bruk:
    python3 day03/solution.py             # kjører på input.txt
    python3 day03/solution.py example1    # kjører på example1.txt

Forventede svar:
    example    1  2  3  4  5  6  7  8  9  10  11  12  13  14  15  16   17
    Del 1      1  1  1  1  2  2  2  2  5  30   0   0   0   5   0   1   91
    Del 2      1  1  1  5  2  2  4  3  6  50   1   1   1   6   6   5  196
"""

import itertools
import sys
import time
from pathlib import Path

HERE = Path(__file__).parent


def read_input(name: str) -> str:
    """Leser en fil som ligger i samme mappe som dette skriptet."""
    return (HERE / name).read_text().strip("\n")


def parse(raw: str):
    """Gjør råteksten om til en liste av rader, der '#' er et tre."""
    lines = raw.splitlines()
    return lines


def part1(data) -> int:
    res = 0

    for i in range(len(data)):
        row = data[i]
        tree_cols = [j for j, ch in enumerate(row) if ch == "#"]

        all_col_pairs = itertools.combinations(tree_cols, 2)

        for c0, c1 in all_col_pairs:
            side_len = c1 - c0

            if side_len == 0 or i + side_len >= len(data):
                continue

            c2 = data[i + side_len][c0]
            c3 = data[i + side_len][c1]

            res += 1 if c2 == "#" and c3 == "#" else 0

    return res


def part2(data) -> int:
    res = 0
    all_trees = get_all_trees(data)

    for c0 in all_trees:
        candidates = [t for t in all_trees if t[0] > c0[0] and t[1] >= c0[1]]

        for c1 in candidates:
            row_len = c1[0] - c0[0]
            col_len = c1[1] - c0[1]

            c2 = (c0[0] + col_len, c0[1] - row_len)
            c3 = (c2[0] + row_len, c2[1] + col_len)

            if c2 in all_trees and c3 in all_trees:
                res += 1

    return res


def part2_alternative(data) -> int:
    res = 0
    trees = get_all_trees(data)

    for r0, c0 in trees:
        for r1, c1 in trees:
            row_len, col_len = r1 - r0, c1 - c0

            # Bare én av de fire rotasjonene av en side har row_len > 0 og
            # col_len >= 0, så hvert kvadrat telles nøyaktig én gang.
            if row_len <= 0 or col_len < 0:
                continue

            c2 = (r0 + col_len, c0 - row_len)
            c3 = (r1 + col_len, c1 - row_len)

            if c2 in trees and c3 in trees:
                res += 1

    return res


def get_all_trees(data):
    all_trees = set()

    for i in range(len(data)):
        row = data[i]

        for j in range(len(row)):
            if row[j] == "#":
                all_trees.add((i, j))

    return all_trees


def main() -> None:
    filename = sys.argv[1] + ".txt" if len(sys.argv) > 1 else "input.txt"
    data = parse(read_input(filename))
    print(f"Input: {filename}")

    for name, fn in (("Del 1", part1), ("Del 2", part2_alternative)):
        start = time.perf_counter()
        result = fn(data)
        ms = (time.perf_counter() - start) * 1000
        print(f"{name}: {result}   ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
