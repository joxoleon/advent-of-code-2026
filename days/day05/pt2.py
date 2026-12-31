#!/usr/bin/env python3
"""Advent of Code 2026 - Day 05 Part 1"""

import sys
import time
from pathlib import Path
from collections import deque


def load_input() -> list[str]:
    """Return the lines of input.txt, or of example.txt when run with --example."""
    name = "example.txt" if "--example" in sys.argv[1:] else "input.txt"
    path = Path(__file__).parent / name
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    if not text.strip():
        sys.exit(f"{path} is missing or empty: paste your puzzle data into it first.")
    return text.rstrip("\n").split("\n")


# ----------------------------------------------------------------------

def parse_button(token: str) -> tuple:
    token = token[1:-1]  # Strip brackets

    if token == "oct":
        return ("oct",)

    if token == "bksp":
        return ("bksp",)

    if token.startswith("*"):
        return ("mul", int(token[1:]))

    if token.startswith("/"):
        return ("div", int(token[1:]))

    if "->" in token:
        a, b = token.split("->")
        return ("replace", a, b)

    return ("append", token)


def evaluate(button: tuple, value: int) -> int:
    match button:
        case ("oct",):
            return int(f"{value:o}")

        case ("bksp",):
            return value // 10

        case ("mul", a):
            return value * a

        case ("div", a):
            return value // a

        case ("replace", a, b):
            return int(str(value).replace(a, b))

        case ("append", a):
            return int(str(value) + a)

        case _:
            raise ValueError(f"Unknown button: {button}")


def solve(lines: list[str]) -> int | str | None:
    buttons = [parse_button(token) for token in lines[0].split(" ")]
    distinct_values = set()

    queue = deque([(button, 0) for button in buttons])
    val = 0
    while queue:
        b, val = queue.popleft()
        nv = evaluate(b, val)
        if nv in distinct_values or nv > 9999 or nv < -9999:
            continue
        distinct_values.add(nv)
        for nb in buttons:
            queue.append((nb, nv))
    
    return sum(distinct_values)
        
        
        
                

if __name__ == "__main__":
    data = load_input()
    start = time.perf_counter()
    answer = solve(data)
    elapsed = time.perf_counter() - start
    print(answer)
    print(f"Solved in {elapsed:.3f}s", file=sys.stderr)
