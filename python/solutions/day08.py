"""Day 08: Word Pass."""

import re

from aoc.run import run


def parse(text: str) -> tuple[str, int, int]:
    m = re.search(r"Seed:\s*(\S+)\s+Password start:\s*(\d+)\s+Password length:\s*(\d+)", text)
    assert m, "unexpected input format"
    return m.group(1), int(m.group(2)), int(m.group(3))


def extend(seed: str, size: int) -> str:
    """Apply steps 1, 2, ... until the string has at least `size` letters."""
    s = seed
    n = 0
    while len(s) < size:
        n += 1
        s += s[n - 1 : 2 * n - 1][::-1]
    return s


def part1(text: str) -> str:
    seed, start, length = parse(text)
    s = extend(seed, start - 1 + length)
    return s[start - 1 : start - 1 + length]


def part2(text: str) -> int:
    return 0


if __name__ == "__main__":
    run(8, part1, part2)
