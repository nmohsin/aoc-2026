"""Day 00: smoke test - sum all integers in the input."""

from aoc.parse import ints
from aoc.run import run


def part1(text: str) -> int:
    return sum(ints(text))


def part2(text: str) -> int:
    return 0


if __name__ == "__main__":
    run(0, part1, part2)
