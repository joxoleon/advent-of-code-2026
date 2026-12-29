# advent-of-code-2026

My Python solutions for [Advent of Code 2026](https://adventofcode.com/2026).

## Structure

```
days/
├── day01/
│   ├── pt1.py       # Part 1 solution
│   ├── pt2.py       # Part 2 solution
│   ├── example.txt  # Example from the puzzle text (not committed)
│   └── input.txt    # Your puzzle input (not committed)
├── day02/
│   └── ...
└── day12/
    └── ...
```

## Usage

1. Paste the puzzle's example into `example.txt` and your input into `input.txt`
2. Write the solution in `solve()`, which gets the input as a list of lines and returns the answer
3. Run it:

```bash
python3 days/day01/pt1.py --example  # Run on example.txt
python3 days/day01/pt1.py            # Run on input.txt
```

Each file is self-contained and uses only the standard library.

Inputs are gitignored because Advent of Code [asks people not to share them](https://adventofcode.com/about),
so create the `.txt` files yourself after a fresh clone.
