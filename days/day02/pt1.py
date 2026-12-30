#!/usr/bin/env python3
"""Advent of Code 2026 - Day 02 Part 1"""

import sys
import time
from pathlib import Path


def load_input() -> list[str]:
    """Return the lines of input.txt, or of example.txt when run with --example."""
    name = "example.txt" if "--example" in sys.argv[1:] else "input.txt"
    path = Path(__file__).parent / name
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    if not text.strip():
        sys.exit(f"{path} is missing or empty: paste your puzzle data into it first.")
    return text.rstrip("\n").split("\n")


# ----------------------------------------------------------------------


def solve(lines: list[str]) -> int | str | None:
    wp = "roygbv"
    curr_index = 0
    total = 0
    
    for line in lines:
        for c in line:
            next_index = wp.index(c)
            total += (next_index - curr_index) % 6 or 6
            curr_index = next_index
        
    return total
        


if __name__ == "__main__":
    data = load_input()
    start = time.perf_counter()
    answer = solve(data)
    elapsed = time.perf_counter() - start
    print(answer)
    print(f"Solved in {elapsed:.3f}s", file=sys.stderr)
