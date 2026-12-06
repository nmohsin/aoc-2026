"""Day 03: Foggy Forest."""

from itertools import permutations

from aoc.run import run


def count_squares(text: str, *, rotated: bool) -> int:
    trees = {
        (r, c) for r, line in enumerate(text.splitlines()) for c, ch in enumerate(line) if ch == "#"
    }
    count = 0
    for (r1, c1), (r2, c2) in permutations(trees, 2):
        dr, dc = r2 - r1, c2 - c1
        # Count each square once, by its one edge pointing from horizontal-right
        # (inclusive) up to vertical (exclusive); part 1 allows only flat edges.
        if dc <= 0 or dr > 0 or (dr != 0 and not rotated):
            continue
        # The other two corners: the edge rotated 90 degrees anticlockwise.
        if (r1 - dc, c1 + dr) in trees and (r2 - dc, c2 + dr) in trees:
            count += 1
    return count


def part1(text: str) -> int:
    return count_squares(text, rotated=False)


def part2(text: str) -> int:
    return count_squares(text, rotated=True)


if __name__ == "__main__":
    run(3, part1, part2)
