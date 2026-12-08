"""
Advent of Code 2026 – Dag 05: Rhythmic Factory
https://adventofcode.com/2026/day/5

Bruk:
    python3 day05/solution.py            # kjører på input.txt
    python3 day05/solution.py example    # kjører på example.txt

Forventede svar (example):
    Del 1         4268
    Del 2     35332647
"""

import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).parent


def read_input(name: str) -> str:
    """Leser en fil som ligger i samme mappe som dette skriptet."""
    return (HERE / name).read_text().strip("\n")


def parse(raw: str):
    """Gjør råteksten om til en datastruktur som er lett å jobbe med."""
    buttons = raw.splitlines()[0].split()
    return buttons


def parse_button(raw: str):
    m = re.fullmatch(r"\[(\d+)\]", raw)
    if m:
        return ("append", m.group(1))

    m = re.fullmatch(r"\[\*(\d+)\]", raw)
    if m:
        return ("multiply", int(m.group(1)))

    m = re.fullmatch(r"\[/(\d+)\]", raw)
    if m:
        return ("divide", int(m.group(1)))

    m = re.fullmatch(r"\[(\d+)->(\d+)\]", raw)
    if m:
        return ("substitute", m.group(1), m.group(2))

    if raw == "[oct]":
        return ("oct",)

    if raw == "[bksp]":
        return ("bksp",)

    raise ValueError(f"Ukjent knapp: {raw}")


def press(num: int, button) -> int:
    if button[0] == "append":
        return int(str(num) + button[1])
    elif button[0] == "substitute":
        return int(str(num).replace(button[1], button[2]))
    elif button[0] == "multiply":
        return num * button[1]
    elif button[0] == "divide":
        return num // button[1]
    elif button[0] == "oct":
        return int(oct(num)[2:])
    elif button[0] == "bksp":
        return int(str(num)[:-1]) if num > 9 else 0
    else:
        raise ValueError(f"Ukjent knapp: {button}")


def calculate(data, max_steps=None, limit=None) -> int:
    buttons = [parse_button(b) for b in data]
    nums_all = {0}
    nums_curr = {0}
    curr_step = 0

    while max_steps is None or curr_step < max_steps:
        nums_next = set()

        for num in nums_curr:
            for button in buttons:
                new_num = press(num, button)
                if new_num in nums_all:
                    continue

                if limit is None or new_num <= limit:
                    nums_next.add(new_num)

        if len(nums_next) == 0:
            break

        nums_curr = nums_next
        nums_all.update(nums_curr)
        curr_step += 1

    return sum(nums_all)


def main() -> None:
    filename = "example.txt" if "example" in sys.argv[1:] else "input.txt"
    data = parse(read_input(filename))
    print(f"Input: {filename}")

    for name, max_steps, limit in (("Del 1", 3, None), ("Del 2", None, 9999)):
        start = time.perf_counter()
        result = calculate(data, max_steps, limit)
        ms = (time.perf_counter() - start) * 1000
        print(f"{name}: {result}   ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
