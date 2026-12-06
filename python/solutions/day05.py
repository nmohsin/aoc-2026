"""Day 05: Rhythmic Factory."""

import re
from collections.abc import Callable

from aoc.run import run

Button = Callable[[int], int]


def append(a: str) -> Button:
    return lambda v: int(a) if v == 0 else int(f"{v}{a}")


def replace(a: str, b: str) -> Button:
    # Leading zeros from a replace (e.g. 101 with 1->0) are dropped by int().
    return lambda v: int(str(v).replace(a, b))


def parse_button(label: str) -> Button:
    if label == "oct":
        return lambda v: int(oct(v)[2:])
    if label == "bksp":
        return lambda v: v // 10
    if label.startswith("*"):
        k = int(label[1:])
        return lambda v: v * k
    if label.startswith("/"):
        k = int(label[1:])
        return lambda v: v // k
    if "->" in label:
        a, b = label.split("->")
        return replace(a, b)
    return append(label)


def parse(text: str) -> list[Button]:
    return [parse_button(label) for label in re.findall(r"\[([^\]]+)\]", text)]


def reachable(
    buttons: list[Button], presses: int | None = None, cap: int | None = None
) -> set[int]:
    """Every value reachable from 0 in at most `presses` presses (unlimited if None).

    Level-by-level BFS. A press whose result would exceed `cap` does nothing, so it
    yields the current value, which is already seen; we just drop it.
    """
    seen = {0}
    frontier = {0}
    depth = 0
    while frontier and (presses is None or depth < presses):
        nxt = {press(v) for v in frontier for press in buttons}
        if cap is not None:
            nxt = {v for v in nxt if v <= cap}
        frontier = nxt - seen
        seen |= frontier
        depth += 1
    return seen


def part1(text: str) -> int:
    return sum(reachable(parse(text), presses=3))


def part2(text: str) -> int:
    return sum(reachable(parse(text), cap=9999))


if __name__ == "__main__":
    run(5, part1, part2)
