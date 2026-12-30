#!/usr/bin/env python3
"""Advent of Code 2026 - Day 03 Part 1"""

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
    R, C = len(lines), len(lines[0])
    m = lines # Matrix
    
    res = 0
    for r in range(R):
        for c in range(C):
            if m[r][c] == "#":
                # Check squares
                max_inc = min(R - r, C - c) # this determines the max movement we do
                for i in range(1, max_inc):
                    if m[r][c + i] == "#" and m[r + i][c] == "#" and m[r + i][c + i] == "#":
                        res += 1
    
    return res
                        
            
    


if __name__ == "__main__":
    data = load_input()
    start = time.perf_counter()
    answer = solve(data)
    elapsed = time.perf_counter() - start
    print(answer)
    print(f"Solved in {elapsed:.3f}s", file=sys.stderr)
