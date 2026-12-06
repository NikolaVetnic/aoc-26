"""
Advent of Code 2026 – Dag 02: Fulminating Farmland
https://adventofcode.com/2026/day/2

Bruk:
    python3 day02/solution.py            # kjører på input.txt
    python3 day02/solution.py example1   # kjører på example1.txt
"""

import sys
import time
from pathlib import Path

HERE = Path(__file__).parent

PATTERN = "roygbv"  # stien gjentas i det uendelige; roboten starter på "r"

COLORS = {letter: i for i, letter in enumerate(PATTERN)}

NUM_COLORS = len(COLORS)


def read_input(name: str) -> str:
    """Leser en fil som ligger i samme mappe som dette skriptet."""
    return (HERE / name).read_text().strip()


def parse(raw: str):
    """Gjør råteksten om til en datastruktur som er lett å jobbe med."""
    return [COLORS[x] for x in raw]


def distance(current, target) -> int:
    """Hvor mange steg fremover fra fargen current til neste target?"""
    if current < target:
        return target - current
    else:
        return NUM_COLORS - current + target


def part1(data) -> int:
    return total_distance(data)


def part2(data) -> int:
    sorted_data = sorted(
        data,
        reverse=True,
        key=lambda num: NUM_COLORS if num == 0 else num)
    return total_distance(sorted_data)


def total_distance(data) -> int:
    pos = 0
    res = 0
    for next_pos in data:
        res += distance(pos, next_pos)
        pos = next_pos
    return res


def main() -> None:
    filename = sys.argv[1] + ".txt" if len(sys.argv) > 1 else "input.txt"
    data = parse(read_input(filename))
    print(f"Input: {filename}")

    for name, fn in (("Del 1", part1), ("Del 2", part2)):
        start = time.perf_counter()
        result = fn(data)
        ms = (time.perf_counter() - start) * 1000
        print(f"{name}: {result}   ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
