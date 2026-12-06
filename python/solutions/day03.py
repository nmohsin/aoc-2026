"""Day 03: Foggy Forest."""

from itertools import combinations

from aoc.run import run


def part1(text: str) -> int:
    rows = [[c for c, ch in enumerate(line) if ch == "#"] for line in text.splitlines()]
    trees = {(r, c) for r, cols in enumerate(rows) for c in cols}
    count = 0
    for r, cols in enumerate(rows):
        # Each pair in a row is a square's top edge; look down by its length.
        for c1, c2 in combinations(cols, 2):
            d = c2 - c1
            if (r + d, c1) in trees and (r + d, c2) in trees:
                count += 1
    return count


def part2(text: str) -> int:
    return 0


if __name__ == "__main__":
    run(3, part1, part2)
