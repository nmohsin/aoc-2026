"""Day 01: Dusty Shed."""
import sys
from collections import Counter
from math import prod

from aoc.parse import ints, read_input


def part1(text: str) -> int:
    counts = Counter(ints(text))
    return prod(k for k, _ in counts.most_common(3))


def part2(text: str) -> int:
    counts = Counter(ints(text))
    return prod(sorted(counts, key=counts.get)[:3])


if __name__ == "__main__":
    text = open(sys.argv[1]).read() if len(sys.argv) > 1 else read_input(1)
    print(part1(text))
    print(part2(text))
