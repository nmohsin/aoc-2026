"""Day 02: Fulminating Farmland."""

from collections import Counter

from aoc.run import run

RING = "roygbv"


def dist(src: str, dst: str) -> int:
    """Forward distance on the ring; a 0 step becomes a full lap of 6."""
    return (RING.index(dst) - RING.index(src) - 1) % len(RING) + 1


def part1(text: str) -> int:
    pos = "r"
    total = 0
    for ch in text.strip():
        total += dist(pos, ch)
        pos = ch
    return total


def part2(text: str) -> int:
    # Use up the current letter (6 per copy after the jump in), then jump to the
    # remaining letter furthest ahead. Starting on r, every r is a full lap.
    counts = Counter(text.strip())
    pos = "r"
    total = 0
    while counts:
        nxt = max(counts, key=lambda ch: dist(pos, ch))
        total += dist(pos, nxt) + 6 * (counts.pop(nxt) - 1)
        pos = nxt
    return total


if __name__ == "__main__":
    run(2, part1, part2)
