"""Day 01: Dusty Shed."""

from collections import Counter
from math import prod

from aoc.parse import ints
from aoc.run import run


def part1(text: str) -> int:
    counts = Counter(ints(text))
    return prod(k for k, _ in counts.most_common(3))


def part2(text: str) -> int:
    counts = Counter(ints(text))
    return prod(sorted(counts, key=lambda k: counts[k])[:3])


if __name__ == "__main__":
    run(1, part1, part2)
