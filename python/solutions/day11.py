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


def execute(prog: list[Instr], acc: int) -> int:
    for kind, x, cmp, y in prog:
        if cmp == "<" and not acc < y:
            continue
        if cmp == ">" and not acc > y:
            continue
        acc = acc + x if kind == "add" else x - acc
    return acc


def part1(text: str) -> int:
    return execute(parse(text), 2026)


def part2(text: str) -> int:
    return 0


if __name__ == "__main__":
    run(11, part1, part2)
