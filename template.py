"""
Advent of Code 2026 – Dag XX
https://adventofcode.com/2026/day/XX

Bruk:
    python3 dayXX/solution.py            # kjører på input.txt
    python3 dayXX/solution.py example    # kjører på example.txt
"""

import sys
import time
from pathlib import Path

HERE = Path(__file__).parent


def read_input(name: str) -> str:
    """Leser en fil som ligger i samme mappe som dette skriptet."""
    return (HERE / name).read_text().strip("\n")


def parse(raw: str):
    """Gjør råteksten om til en datastruktur som er lett å jobbe med."""
    lines = raw.splitlines()
    return lines


def part1(data) -> int:
    # TODO
    return 0


def part2(data) -> int:
    # TODO
    return 0


def main() -> None:
    filename = "example.txt" if "example" in sys.argv[1:] else "input.txt"
    data = parse(read_input(filename))
    print(f"Input: {filename}")

    for name, fn in (("Del 1", part1), ("Del 2", part2)):
        start = time.perf_counter()
        result = fn(data)
        ms = (time.perf_counter() - start) * 1000
        print(f"{name}: {result}   ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
