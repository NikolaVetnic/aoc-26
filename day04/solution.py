"""
Advent of Code 2026 – Dag 04: Perilous Pier
https://adventofcode.com/2026/day/4

Bruk:
    python3 day04/solution.py             # kjører på input.txt
    python3 day04/solution.py example     # kjører på example.txt

Forventede svar:
    example    1
    Del 1     16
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
    return sum(minimum_period(line) for line in data)


def part2(data) -> int:
    return minimum_period("".join(data))


def minimum_period(s: str) -> int:
    """Returnerer den minste perioden til en streng."""
    for period in range(1, len(s) + 1):
        pattern = {}

        for i, c in enumerate(s):
            if c == '?':
                continue

            mod = i % period

            # Er mønsterets posisjon allerede opptatt av en annen bokstav?
            if mod in pattern and pattern[mod] != c:
                break

            pattern[mod] = c
        else:
            return period

    # Den eneste mulige perioden er lengden på selve strengen.
    return len(s)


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
