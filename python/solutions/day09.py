"""Day 09: Peaceful Parlor."""

import copy
from collections import deque

from aoc.run import run

UNKNOWN, PRESENT, ABSENT = 0, 1, 2

DIRS = "UDLR"
SHAPES = {
    "|": "UD",
    "-": "LR",
    "F": "DR",
    "7": "DL",
    "L": "UR",
    "J": "UL",
}
SHAPE_OF = {frozenset(dirs): sym for sym, dirs in SHAPES.items()}
BASE = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


class Contradiction(Exception):
    pass


class Board:
    """Edge states on a '#'-padded grid, with local deduction.

    Rules for each tile: (1) two edges absent -> the other two present;
    (2) two edges present -> the other two absent. With `loop_rule`, also
    (3) an unknown edge joining the two ends of one chain is absent unless
    that chain already covers every tile.
    """

    def __init__(self, text: str, loop_rule: bool) -> None:
        rows = text.strip("\n").splitlines()
        self.h, self.w = len(rows), len(rows[0]) + 2
        pad = "#" * self.w
        self.cells = pad + "".join(f"#{row}#" for row in rows) + pad
        n = len(self.cells)
        self.off = {"U": -self.w, "D": self.w, "L": -1, "R": 1}
        self.loop_rule = loop_rule
        self.edges = [UNKNOWN] * (2 * n)
        # Chain bookkeeping (loop_rule only): for a chain endpoint, `other` is the
        # far endpoint and `size` the chain's tile count. A lone tile is its own chain.
        self.other = list(range(n))
        self.size = [1] * n
        self.tiles = [i for i, ch in enumerate(self.cells) if ch != "#"]
        self.total = len(self.tiles)
        self.closed = False
        self.queue: deque[int] = deque()

        for i in self.tiles:
            ch = self.cells[i]
            for d in DIRS:
                if self.cells[i + self.off[d]] == "#":
                    self.set(i, d, ABSENT)
                elif ch in SHAPES:
                    self.set(i, d, PRESENT if d in SHAPES[ch] else ABSENT)
        self.queue.extend(self.tiles)
        self.propagate()

    def copy(self) -> Board:
        b = copy.copy(self)
        b.edges, b.other, b.size = self.edges[:], self.other[:], self.size[:]
        b.queue = deque()
        return b

    def _idx(self, i: int, d: str) -> int:
        if d == "R":
            return 2 * i
        if d == "D":
            return 2 * i + 1
        if d == "L":
            return 2 * (i - 1)
        return 2 * (i - self.w) + 1

    def get(self, i: int, d: str) -> int:
        return self.edges[self._idx(i, d)]

    def degree(self, i: int) -> int:
        return sum(self.get(i, d) == PRESENT for d in DIRS)

    def set(self, i: int, d: str, state: int) -> None:
        k = self._idx(i, d)
        old = self.edges[k]
        if old == state:
            return
        if old != UNKNOWN:
            raise Contradiction
        self.edges[k] = state
        j = i + self.off[d]
        self.queue.append(i)
        self.queue.append(j)
        if state == PRESENT and self.loop_rule:
            self._link(i, j)

    def _link(self, a: int, b: int) -> None:
        if self.degree(a) > 2 or self.degree(b) > 2:
            raise Contradiction
        ea, eb = self.other[a], self.other[b]
        if ea == b:  # a and b are the two ends of one chain: this closes a loop
            if self.size[a] != self.total:
                raise Contradiction
            self.closed = True
            return
        s = self.size[a] + self.size[b]
        self.other[ea], self.other[eb] = eb, ea
        self.size[ea] = self.size[eb] = s
        if s < self.total:
            for d in DIRS:
                # (A 2-tile chain's ends are joined by the edge just added: skip it.)
                if ea + self.off[d] == eb and self.get(ea, d) == UNKNOWN:
                    self.set(ea, d, ABSENT)

    def propagate(self) -> None:
        while self.queue:
            i = self.queue.popleft()
            if self.cells[i] == "#":
                continue
            states = {d: self.get(i, d) for d in DIRS}
            present = sum(s == PRESENT for s in states.values())
            absent = sum(s == ABSENT for s in states.values())
            if present > 2 or absent > 2:
                raise Contradiction
            if present == 2 and absent < 2:
                fill = ABSENT
            elif absent == 2 and present < 2:
                fill = PRESENT
            else:
                continue
            for d, s in states.items():
                if s == UNKNOWN:
                    self.set(i, d, fill)

    def pick(self) -> tuple[int, str] | None:
        """An unknown edge to branch on: prefer the open end of the longest chain."""
        best, fallback = None, None
        for i in self.tiles:
            unknown = [d for d in DIRS if self.get(i, d) == UNKNOWN]
            if not unknown:
                continue
            if fallback is None:
                fallback = (i, unknown[0])
            if self.degree(i) == 1 and (best is None or self.size[i] > self.size[best[0]]):
                best = (i, unknown[0])
        return best or fallback

    def unknown_tiles(self) -> int:
        return sum(any(self.get(i, d) == UNKNOWN for d in DIRS) for i in self.tiles)

    def grid(self) -> list[str]:
        out = []
        for r in range(1, self.h + 1):
            row = []
            for c in range(1, self.w - 1):
                i = r * self.w + c
                present = frozenset(d for d in DIRS if self.get(i, d) == PRESENT)
                if self.cells[i] == "#":
                    row.append("#")
                else:
                    row.append(SHAPE_OF.get(present, ".") if len(present) == 2 else ".")
            out.append("".join(row))
        return out


def solve_grid(text: str) -> list[str]:
    """Part 1: deduce as many '.' tiles as local rules allow."""
    return Board(text, loop_rule=False).grid()


def solve_loop(text: str) -> tuple[list[str], int, int]:
    """Part 2: complete the board into one closed loop.

    Returns (grid, unknown tiles left after rules 1-3 alone, number of guesses).
    """
    start = Board(text, loop_rule=True)
    unknown_after_rules = start.unknown_tiles()
    guesses = 0
    stack = [start]
    while stack:
        b = stack.pop()
        choice = b.pick()
        if choice is None:
            if b.closed:
                return b.grid(), unknown_after_rules, guesses
            continue
        guesses += 1
        i, d = choice
        for state in (ABSENT, PRESENT):  # PRESENT is pushed last, so tried first
            c = b.copy()
            try:
                c.set(i, d, state)
                c.propagate()
            except Contradiction:
                continue
            stack.append(c)
    raise ValueError("no single loop exists")


def score(grid: list[str]) -> int:
    return sum(
        BASE[ch] * (1 + r + 1000 * c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch in BASE
    )


def part1(text: str) -> int:
    return score(solve_grid(text))


def part2(text: str) -> int:
    return score(solve_loop(text)[0])


if __name__ == "__main__":
    run(9, part1, part2)
