#!/usr/bin/env python3
"""Advent of Code 2026 - Day 03 Part 2"""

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
                for nr in range(r, R):
                    for nc in range(c + 1, C):
                        if m[nr][nc] == "#":
                            dr = nr - r
                            dc = nc - c
                            
                            # Now just check the bottom two positions if they actually exist within the matrix
                            tr, tc = nr + dc, nc - dr
                            fr, fc = r + dc, c - dr

                            if 0 <= tr < R and 0 <= tc < C and 0 <= fr < R and 0 <= fc < C:
                                if m[tr][tc] == "#" and m[fr][fc] == "#":
                                    res += 1

    
    return res

if __name__ == "__main__":
    data = load_input()
    start = time.perf_counter()
    answer = solve(data)
    elapsed = time.perf_counter() - start
    print(answer)
    print(f"Solved in {elapsed:.3f}s", file=sys.stderr)
