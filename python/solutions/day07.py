"""Day 07: Lava Flows."""

import re

from aoc.run import run

Point = tuple[int, int]

AT = re.compile(r"([A-Z]+) is at (-?\d+),(-?\d+)")
OFFSET = re.compile(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)")
BETWEEN = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


def parse(text: str) -> dict[str, tuple]:
    """Map each name to ("at", point), ("offset", delta, ref) or ("between", ref, ref).

    Names may be defined more than once; only names reachable from the target matter,
    so later definitions simply overwrite earlier ones.
    """
    defs: dict[str, tuple] = {}
    for line in text.splitlines():
        if m := AT.fullmatch(line):
            defs[m[1]] = ("at", (int(m[2]), int(m[3])))
        elif m := OFFSET.fullmatch(line):
            defs[m[1]] = ("offset", (int(m[2]), int(m[3])), m[4])
        elif m := BETWEEN.fullmatch(line):
            defs[m[1]] = ("between", m[2], m[3])
        elif line.strip():
            raise ValueError(f"unparsed line: {line!r}")
    return defs


def locate(defs: dict[str, tuple], target: str) -> Point:
    """Resolve target recursively, memoizing every location resolved on the way."""
    memo: dict[str, Point] = {}
    in_progress: set[str] = set()

    def resolve(name: str) -> Point:
        if name in memo:
            return memo[name]
        if name in in_progress:
            raise ValueError(f"cycle through {name}")
        in_progress.add(name)
        match defs[name]:
            case ("at", p):
                result = p
            case ("offset", (dx, dy), ref):
                x, y = resolve(ref)
                result = (x + dx, y + dy)
            case ("between", a, b):
                (ax, ay), (bx, by) = resolve(a), resolve(b)
                assert (ax + bx) % 2 == 0 and (ay + by) % 2 == 0, f"half-unit midpoint at {name}"
                result = ((ax + bx) // 2, (ay + by) // 2)
            case other:
                raise ValueError(f"bad definition for {name}: {other}")
        in_progress.discard(name)
        memo[name] = result
        return result

    return resolve(target)


def part1(text: str) -> str:
    x, y = locate(parse(text), "SHOVEL")
    return f"{x},{y}"


def part2(text: str) -> int:
    return 0


if __name__ == "__main__":
    run(7, part1, part2)
