#!/usr/bin/env python3
"""Advent of Code 2026 - Day 06 Part 1"""

import sys
import time
from pathlib import Path
from collections import defaultdict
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


def solve(lines: list[str]) -> int | str | None:
    graph = defaultdict(set)
    corners = []
    
    for line in lines:
        lrsplit = line.split("-")
        left = int(lrsplit[0])
        right_args = lrsplit[1].split(",")
        maps_to = [int(i) for i in right_args]
        graph[left].update(maps_to)
        for node in maps_to:
            graph[node].add(left)
    
    for n, e in graph.items():
        if len(e) == 2:
            corners.append(n)
            
    # We traverse from every corner keeping the distances for every node
    corner_distances = []
    
    for c in corners:
        q = deque([(c, 0)])
        dst = defaultdict(lambda: -1)
        
        while q:
            node, d = q.popleft()
            if dst[node] != -1:
                continue
            dst[node] = d
            
            for n in graph[node]:
                q.append((n, d + 1))
    
        corner_distances.append(dst)


    for node in graph.keys():
        dst = corner_distances[0][node]
        found = True
        for i in range(1, len(corner_distances)):
            if dst != corner_distances[i][node]:
                found = False
                break
                
        if found:
            return node
            
        


if __name__ == "__main__":
    data = load_input()
    start = time.perf_counter()
    answer = solve(data)
    elapsed = time.perf_counter() - start
    print(answer)
    print(f"Solved in {elapsed:.3f}s", file=sys.stderr)
