#!/usr/bin/env python3
"""Advent of Code 2026 - Day 04 Part 1"""

import sys
import time
from pathlib import Path
from collections import Counter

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
    
    total = 0
    for line in lines:
        # Configure min chars
        c = Counter(line)
        min_chars = len(c.keys())
        if c.__contains__("?"):
            min_chars -= 1
            if min_chars <= 0:
                min_chars = 1
   
        for mc in range(min_chars, len(line) + 1):
            slots = [""] * mc
            conflict = False
            for i, c in enumerate(line):
                if c != "?":
                    ind = i % mc                     
                    if slots[ind] and slots[ind] != c:
                        # This is a conflict
                        conflict = True
                        break
                    else:
                        slots[ind] = c
            
            if not conflict:
                total += mc
                print(mc)
                break
    
    return total
                        

if __name__ == "__main__":
    data = load_input()
    start = time.perf_counter()
    answer = solve(data)
    elapsed = time.perf_counter() - start
    print(answer)
    print(f"Solved in {elapsed:.3f}s", file=sys.stderr)
