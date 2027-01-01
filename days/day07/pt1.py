#!/usr/bin/env python3
"""Advent of Code 2026 - Day 07 Part 1"""

import sys
import time
from pathlib import Path
from enum import Enum


def load_input() -> list[str]:
    """Return the lines of input.txt, or of example.txt when run with --example."""
    name = "example.txt" if "--example" in sys.argv[1:] else "input.txt"
    path = Path(__file__).parent / name
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    if not text.strip():
        sys.exit(f"{path} is missing or empty: paste your puzzle data into it first.")
    return text.rstrip("\n").split("\n")


# ----------------------------------------------------------------------

class Relations(Enum):
    at = 1
    between = 2
    frm = 3
class Destination:
    def __init__(self, desc: str):
        self.desc = desc
        spl = desc.split(" ")
        self.id = spl[0]
        self.x = None
        self.y = None
        if "at" in desc:
            points = spl[-1].split(",")
            self.x = int(points[0])
            self.y = int(points[1])
            self.rel = Relations.at
        if "between" in desc:
            self.btween1 = spl[-3]
            self.between2 = spl[-1]
            self.rel = Relations.between
        if "from" in desc:
            self.dest_from = spl[-1]
            points = spl[-3].split(",")
            self.dx = int(points[0])
            self.dy = int(points[1])
            self.rel = Relations.frm
    
    def __repr__(self):
        res = str(f"id: {self.id}, relation: {self.rel}")
        

def dfs(d: Destination, destinations: dict) -> tuple[int, int]:

    if d.rel == Relations.frm:
        from_x, from_y = dfs(destinations[d.dest_from], destinations)
        d.x = from_x + d.dx
        d.y = from_y + d.dy
    
    elif d.rel == Relations.between:
        x1,y1 = dfs(destinations[d.btween1], destinations)
        x2, y2 = dfs(destinations[d.between2], destinations)
        d.x = (x1 + x2) / 2
        d.y = (y1 + y2) / 2
    
    return (d.x, d.y)
        
        


def solve(lines: list[str]) -> int | str | None:

    destinations = {}
    for line in lines:
        d = Destination(line)
        destinations[d.id] = d

    return dfs(destinations["SHOVEL"], destinations)
        


if __name__ == "__main__":
    data = load_input()
    start = time.perf_counter()
    answer = solve(data)
    elapsed = time.perf_counter() - start
    print(answer)
    print(f"Solved in {elapsed:.3f}s", file=sys.stderr)
