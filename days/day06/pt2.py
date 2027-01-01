#!/usr/bin/env python3
"""Advent of Code 2026 - Day 06 Part 2"""

import sys
import time
from pathlib import Path
from collections import defaultdict, deque


def load_input() -> list[str]:
    name = "example.txt" if "--example" in sys.argv[1:] else "input.txt"
    path = Path(__file__).parent / name
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    if not text.strip():
        sys.exit(f"{path} is missing or empty.")
    return text.splitlines()


# ----------------------------------------------------------------------


def bfs(graph: dict[int, set[int]], start: int) -> dict[int, int]:
    distances = {start: 0}
    q = deque([start])

    while q:
        node = q.popleft()

        for neighbor in graph[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                q.append(neighbor)

    return distances


def solve(lines: list[str]) -> str:
    graph = defaultdict(set)

    # Construct the undirected graph
    for line in lines:
        left, right = line.split("-")
        node = int(left)

        for neighbor in map(int, right.split(",")):
            graph[node].add(neighbor)
            graph[neighbor].add(node)

    # Identify corners and calculate distances
    corners = [n for n in graph if len(graph[n]) == 2]
    corner_distances = [bfs(graph, c) for c in corners]

    anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    target = 2026

    def target_diagonal(sign: int) -> int:
        for distances in corner_distances:
            # All three anchors must produce the same offset
            offsets = {
                r + sign * c - distances[node]
                for node, (r, c) in anchors.items()
            }

            if len(offsets) == 1:
                return distances[target] + offsets.pop()

        raise ValueError("No matching corner found")

    row_plus_col = target_diagonal(1)
    row_minus_col = target_diagonal(-1)

    row = (row_plus_col + row_minus_col) // 2
    col = (row_plus_col - row_minus_col) // 2

    return f"{row},{col}"


if __name__ == "__main__":
    data = load_input()
    start = time.perf_counter()
    answer = solve(data)
    elapsed = time.perf_counter() - start
    print(answer)
    print(f"Solved in {elapsed:.3f}s", file=sys.stderr)