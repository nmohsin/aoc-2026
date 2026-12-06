"""Day 04: Perilous Pier."""

from aoc.run import run


def min_period(barcode: str) -> int:
    """Shortest instruction length whose repetition matches every known color."""
    n = len(barcode)
    for length in range(1, n + 1):
        if all(len(set(barcode[r::length]) - {"?"}) <= 1 for r in range(length)):
            return length
    return n


def part1(text: str) -> int:
    return sum(min_period(line) for line in text.split())


def part2(text: str) -> int:
    return min_period("".join(text.split()))


if __name__ == "__main__":
    run(4, part1, part2)
