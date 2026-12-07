"""Day 07: Lava Flows."""

import re
from fractions import Fraction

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


Row = dict[str, Fraction]  # name -> coefficient
Rhs = tuple[Fraction, Fraction]  # right-hand side for the x and y axes


def equations(text: str) -> list[tuple[Row, Rhs]]:
    """Read every line as a linear equation over the unknown points (both axes share coefficients).

    at:      N = (x, y)
    offset:  Y - X = (dx, dy)
    between: 2Z - A - B = (0, 0)
    """
    eqs: list[tuple[Row, Rhs]] = []
    for line in text.splitlines():
        row: Row = {}
        if m := AT.fullmatch(line):
            terms, rhs = [(m[1], 1)], (int(m[2]), int(m[3]))
        elif m := OFFSET.fullmatch(line):
            terms, rhs = [(m[1], 1), (m[4], -1)], (int(m[2]), int(m[3]))
        elif m := BETWEEN.fullmatch(line):
            terms, rhs = [(m[1], 2), (m[2], -1), (m[3], -1)], (0, 0)
        elif line.strip():
            raise ValueError(f"unparsed line: {line!r}")
        else:
            continue
        for name, c in terms:
            row[name] = row.get(name, Fraction(0)) + c
        row = {n: c for n, c in row.items() if c}
        eqs.append((row, (Fraction(rhs[0]), Fraction(rhs[1]))))
    return eqs


def solve(text: str, target: str) -> tuple[Fraction, Fraction]:
    """Gauss-Jordan elimination over exact fractions, keeping rows sparse.

    pivots[p] is a row with coefficient 1 on p and no other pivot variable in it,
    so the target is determined exactly when its pivot row has no other terms.
    """
    pivots: dict[str, tuple[Row, Rhs]] = {}
    for row, (rx, ry) in equations(text):
        # Eliminate existing pivots from the new row.
        for p in [n for n in row if n in pivots]:
            f = row.pop(p)
            prow, (px, py) = pivots[p]
            for n, c in prow.items():
                if n == p:
                    continue
                v = row.get(n, Fraction(0)) - f * c
                if v:
                    row[n] = v
                else:
                    row.pop(n, None)
            rx, ry = rx - f * px, ry - f * py
        if not row:
            if rx or ry:
                raise ValueError("inconsistent equations")
            continue
        # Normalize on a new pivot and eliminate it from the existing pivot rows.
        p, f = next(iter(row.items()))
        row = {n: c / f for n, c in row.items()}
        rx, ry = rx / f, ry / f
        for q, (qrow, (qx, qy)) in pivots.items():
            g = qrow.pop(p, None)
            if g is None:
                continue
            for n, c in row.items():
                if n == p:
                    continue
                v = qrow.get(n, Fraction(0)) - g * c
                if v:
                    qrow[n] = v
                else:
                    qrow.pop(n, None)
            pivots[q] = (qrow, (qx - g * rx, qy - g * ry))
        pivots[p] = (row, (rx, ry))
    if target not in pivots or len(pivots[target][0]) != 1:
        raise ValueError(f"{target} is not uniquely determined")
    return pivots[target][1]


def show(x: Fraction, y: Fraction) -> str:
    assert x.denominator == 1 and y.denominator == 1, f"non-integer answer {x},{y}"
    return f"{x},{y}"


def part1(text: str) -> str:
    x, y = locate(parse(text), "SHOVEL")
    return f"{x},{y}"


def part2(text: str) -> str:
    return show(*solve(text, "X"))


if __name__ == "__main__":
    run(7, part1, part2)
