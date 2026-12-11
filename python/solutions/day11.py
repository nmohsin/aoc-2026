"""Day 11: Sprawling Warehouse."""

import re

from aoc.run import run

LINE_RE = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?")

# Instruction: (kind, x, cmp, y) where kind is "add" (acc + x) or "sub" (x - acc),
# and cmp is "<", ">" or None (unconditional, y unused).
Instr = tuple[str, int, str | None, int]


def parse(text: str) -> list[Instr]:
    prog: list[Instr] = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        m = LINE_RE.fullmatch(line)
        if m is None:
            raise ValueError(f"bad line: {line!r}")
        add_x, sub_x, cmp, y = m.groups()
        kind, x = ("add", int(add_x)) if add_x is not None else ("sub", int(sub_x))
        prog.append((kind, x, cmp, int(y) if y is not None else 0))
    return prog


def holds(cmp: str | None, y: int, acc: int) -> bool:
    if cmp == "<":
        return acc < y
    if cmp == ">":
        return acc > y
    return True


def execute(prog: list[Instr], acc: int) -> int:
    for kind, x, cmp, y in prog:
        if holds(cmp, y, acc):
            acc = acc + x if kind == "add" else x - acc
    return acc


def predecessors(instr: Instr, v: int) -> list[int]:
    """Values acc could have had before `instr` so that it equals v afterwards."""
    kind, x, cmp, y = instr
    u = v - x if kind == "add" else x - v
    preds = []
    if holds(cmp, y, u):
        preds.append(u)  # the line fired
    if cmp is not None and not holds(cmp, y, v):
        preds.append(v)  # the line didn't fire
    return preds


LIMIT = 10**7


def preimage_points(prog: list[Instr], target: int) -> set[int]:
    """Every starting acc that the program maps to target, one value at a time.

    The program is a function, so distinct values have disjoint predecessor
    sets. Exponential on the real input; kept as a reference for tests.
    """
    vals = {target}
    for instr in reversed(prog):
        vals = {u for v in vals for u in predecessors(instr, v)}
        if len(vals) > LIMIT:
            raise RuntimeError(f"preimage set grew past {LIMIT}")
    return vals


# Inclusive integer interval; None means unbounded on that side.
Interval = tuple[int | None, int | None]


def intersect(a: Interval, b: Interval) -> Interval | None:
    lo = b[0] if a[0] is None else a[0] if b[0] is None else max(a[0], b[0])
    hi = b[1] if a[1] is None else a[1] if b[1] is None else min(a[1], b[1])
    if lo is not None and hi is not None and lo > hi:
        return None
    return lo, hi


def cond_true(cmp: str | None, y: int) -> Interval:
    if cmp == "<":
        return None, y - 1
    if cmp == ">":
        return y + 1, None
    return None, None


def cond_false(cmp: str, y: int) -> Interval:
    return (y, None) if cmp == "<" else (None, y)


def inverse(kind: str, x: int, iv: tuple[int, int]) -> tuple[int, int]:
    lo, hi = iv
    return (lo - x, hi - x) if kind == "add" else (x - hi, x - lo)


def merge(ivs: list[tuple[int, int]]) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for lo, hi in sorted(ivs):
        if out and lo <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out


def preimage_intervals(prog: list[Instr], target: int) -> list[tuple[int, int]]:
    """Every starting acc that the program maps to target, as merged intervals."""
    ivs = [(target, target)]
    for kind, x, cmp, y in reversed(prog):
        nxt: list[tuple[int, int]] = []
        for iv in ivs:
            parts = [intersect(inverse(kind, x, iv), cond_true(cmp, y))]  # fired
            if cmp is not None:
                parts.append(intersect(iv, cond_false(cmp, y)))  # didn't fire
            for p in parts:
                if p is not None:
                    lo, hi = p
                    assert lo is not None and hi is not None  # bounded input stays bounded
                    nxt.append((lo, hi))
        ivs = merge(nxt)
    return ivs


def part1(text: str) -> int:
    return execute(parse(text), 2026)


def part2(text: str) -> int:
    return sum(hi - lo + 1 for lo, hi in preimage_intervals(parse(text), 2026))


if __name__ == "__main__":
    run(11, part1, part2)
