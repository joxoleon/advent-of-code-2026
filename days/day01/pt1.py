#!/usr/bin/env python3
"""Advent of Code 2026 - Day 01 Part 1"""

import sys
import time
from pathlib import Path
from collections import defaultdict
import heapq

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
    hm = defaultdict(int)
    for line in lines:
        hm[int(line)] += 1
    
    max_heap = []
    
    for k, v in hm.items():
        max_heap.append((-v, k))
    
    heapq.heapify(max_heap)
    res = 1
    for _ in range(3):
        count, key = heapq.heappop(max_heap)
        print(f"Key: {key}, count: {count}")
        res *= (+key)
    
    return res
        


if __name__ == "__main__":
    data = load_input()
    start = time.perf_counter()
    answer = solve(data)
    elapsed = time.perf_counter() - start
    print(answer)
    print(f"Solved in {elapsed:.3f}s", file=sys.stderr)
