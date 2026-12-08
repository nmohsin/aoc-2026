"""Day 08: Word Pass."""

import re
from math import isqrt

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


def letter(seed: str, p: int) -> str:
    """Letter at 0-based position p, traced back through the copies to the seed."""
    while p >= len(seed):
        m = p - len(seed)
        # Step n writes offsets (n-1)n/2 .. n(n+1)/2 - 1 past the seed.
        n = (isqrt(8 * m + 9) - 1) // 2
        if n * (n + 1) // 2 <= m:
            n += 1
        j = m - (n - 1) * n // 2
        p = 2 * n - 2 - j
    return seed[p]


def password(seed: str, start: int, length: int) -> str:
    return "".join(letter(seed, start - 1 + k) for k in range(length))


def part1(text: str) -> str:
    seed, start, length = parse(text)
    s = extend(seed, start - 1 + length)
    return s[start - 1 : start - 1 + length]


def part2(text: str) -> str:
    seed, start, length = parse(text)
    return password(seed, start + 100_000_000_000_000, length)


if __name__ == "__main__":
    run(8, part1, part2)
