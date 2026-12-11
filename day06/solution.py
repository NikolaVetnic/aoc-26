"""
Advent of Code 2026 – Dag 06: Obscured Airfield
https://adventofcode.com/2026/day/6

Bruk:
    python3 day06/solution.py            # kjører på input.txt
    python3 day06/solution.py example    # kjører på example.txt

Forventede svar (example):
    Del 1            6
    Del 2            12,22
"""

from collections import defaultdict
from itertools import product
from math import isqrt
import sys
import time
from pathlib import Path

HERE = Path(__file__).parent
IS_EXAMPLE = "example" in sys.argv[1:]
TARGET_POS_DICT_EXAMPLE = { 1: (11, 20), 2: (10, 22), 3: (12, 20) }
TARGET_ID_EXAMPLE = 7
TARGET_POS_DICT_INPUT = { 1: (47, 30), 2: (29, 59), 3: (56, 35) }
TARGET_ID_INPUT = 2026


def read_input(name: str) -> str:
    """Leser en fil som ligger i samme mappe som dette skriptet."""
    return (HERE / name).read_text().strip("\n")


def parse(raw: str):
    """Gjør råteksten om til en datastruktur som er lett å jobbe med."""
    lines = raw.splitlines()
    return lines


def part1(data) -> int:
    neighbors_dict = neighbors(data)
    corners_set = corners(neighbors_dict)

    sets = []
    visited = []

    for _ in range(4):
        sets.append({corners_set.pop()})
        visited.append(set())

    while True:
        for n in sets[0]:
            if len(neighbors_dict[n]) == 4 and all(n in s for s in (sets[1], sets[2], sets[3])):
                return n

        for i in range(4):
            visited[i] |= sets[i]
            candidates = {nb for node in sets[i] for nb in neighbors_dict[node] if nb not in visited[i]}
            sets[i] = candidates


def part2(data) -> str:
    neighbors_dict = neighbors(data)
    size = isqrt(len(neighbors_dict))
    grid = [[0 for _ in range(size)] for _ in range(size)]

    c0 = corners(neighbors_dict).pop()

    orig_pos_dict = dict()

    grid[0][0] = c0
    orig_pos_dict[c0] = (0, 0)

    first_neighbor = next(iter(neighbors_dict[c0]))
    fill_side(neighbors_dict, grid, first_neighbor, orig_pos_dict, is_horizontal=True)

    second_neighbor = next(iter(neighbors_dict[c0] - {first_neighbor}))
    fill_side(neighbors_dict, grid, second_neighbor, orig_pos_dict, is_horizontal=False)

    for i in range(1, size):
        for j in range(1, size):
            common_neighbor = find_common_neighbor(neighbors_dict[grid[i - 1][j]], neighbors_dict[grid[i][j - 1]], orig_pos_dict)
            grid[i][j] = common_neighbor
            orig_pos_dict[common_neighbor] = (i, j)

    # Del 2: Finn transformasjonen som tar oss fra originalposisjonene til målet
    target_pos_dict = TARGET_POS_DICT_EXAMPLE if IS_EXAMPLE else TARGET_POS_DICT_INPUT
    target_id = TARGET_ID_EXAMPLE if IS_EXAMPLE else TARGET_ID_INPUT

    p1 = orig_pos_dict[1]
    t1 = target_pos_dict[1]

    orig_vectors = [vector(p1, orig_pos_dict[2]), vector(p1, orig_pos_dict[3])]
    target_vectors = [vector(t1, target_pos_dict[2]), vector(t1, target_pos_dict[3])]
    choice = find_transformation(orig_vectors, target_vectors)

    v = transform(vector(p1, orig_pos_dict[target_id]), *choice)
    return f"{t1[0] + v[0]},{t1[1] + v[1]}"


def fill_side(neighbors_dict, grid, curr_node, pos_dict, is_horizontal: bool = True):
    pos_in_grid = get_position_in_grid(1, is_horizontal)
    grid[pos_in_grid[0]][pos_in_grid[1]] = curr_node
    pos_dict[curr_node] = pos_in_grid

    for pos in range(2, len(grid)):
        prev_pos_in_grid = get_position_in_grid(pos - 1, is_horizontal)
        prev_node = grid[prev_pos_in_grid[0]][prev_pos_in_grid[1]]
        prev_neighbors = neighbors_dict[prev_node]

        curr_node = next(n for n in prev_neighbors if len(neighbors_dict[n]) <= 3 and n not in pos_dict)

        pos_in_grid = get_position_in_grid(pos, is_horizontal)
        pos_dict[curr_node] = pos_in_grid
        grid[pos_in_grid[0]][pos_in_grid[1]] = curr_node


def get_position_in_grid(pos, is_horizontal: bool = True) -> tuple:
    return (0, pos) if is_horizontal else (pos, 0)


def find_common_neighbor(neighbors1, neighbors2, pos_dict):
    common_neighbors = neighbors1 & neighbors2
    for n in common_neighbors:
        if n not in pos_dict:
            return n
    return None


def vector(a, b):
    """Vektoren fra punkt a til punkt b."""
    return (b[0] - a[0], b[1] - a[1])


def transform(vec, swap, sign_a, sign_b):
    """Roterer eller speiler en vektor: bytter eventuelt plass, og setter fortegn."""
    a, b = (vec[1], vec[0]) if swap else vec
    return (sign_a * a, sign_b * b)


def find_transformation(orig_vectors, target_vectors):
    """Prøver alle 8 kombinasjonene og returnerer den som passer for ALLE vektorene."""
    for swap, sign_a, sign_b in product((False, True), (1, -1), (1, -1)):
        if all(transform(o, swap, sign_a, sign_b) == t for o, t in zip(orig_vectors, target_vectors)):
            return swap, sign_a, sign_b
    raise ValueError("Fant ingen transformasjon som passer")


def neighbors(data) -> dict:
    connections = defaultdict(set)

    for line in data:
        parts = line.split("-")

        start = int(parts[0])
        end = {int(x) for x in parts[1].split(",")}

        for n in end:
            connections[start].add(n)
            connections[n].add(start)

    return connections


def corners(neighbors_dict) -> set:
    return {k for k, v in neighbors_dict.items() if len(v) == 2}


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
