"""Day 02: Fulminating Farmland."""

from aoc.run import run

RING = "roygbv"


def part1(text: str) -> int:
    pos = 0
    total = 0
    for ch in text.strip():
        target = RING.index(ch)
        # Forward distance on the ring; a 0 step becomes a full lap of 6.
        total += (target - pos - 1) % len(RING) + 1
        pos = target
    return total


def part2(text: str) -> int:
    return 0


if __name__ == "__main__":
    run(2, part1, part2)
