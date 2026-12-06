"""Day 00: smoke test - sum all integers in the input."""
import sys

from aoc.parse import ints, read_input


def part1(text: str) -> int:
    return sum(ints(text))


if __name__ == "__main__":
    text = open(sys.argv[1]).read() if len(sys.argv) > 1 else read_input(0)
    print(part1(text))
