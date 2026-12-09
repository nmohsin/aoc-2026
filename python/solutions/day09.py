"""Day 09: Peaceful Parlor."""

from collections import deque

from aoc.run import run

UNKNOWN, PRESENT, ABSENT = 0, 1, 2

# Directions as (dr, dc); order U, D, L, R.
DIRS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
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


def _edge_key(r: int, c: int, d: str) -> tuple[int, int, int, int]:
    dr, dc = DIRS[d]
    a, b = (r, c), (r + dr, c + dc)
    return (*min(a, b), *max(a, b))


def solve_grid(text: str) -> list[str]:
    """Deduce as many '.' tiles as possible; return the resulting grid (unpadded)."""
    rows = text.strip("\n").splitlines()
    h, w = len(rows), len(rows[0])
    # Pad with an obstruction border so off-board edges are absent like any other.
    grid = [["#"] * (w + 2)] + [["#", *row, "#"] for row in rows] + [["#"] * (w + 2)]
    edges: dict[tuple[int, int, int, int], int] = {}

    def get(r: int, c: int, d: str) -> int:
        return edges.get(_edge_key(r, c, d), UNKNOWN)

    def put(r: int, c: int, d: str, state: int) -> bool:
        """Set an edge; return True if it changed. Assert on contradictions."""
        key = _edge_key(r, c, d)
        old = edges.get(key, UNKNOWN)
        if old == state:
            return False
        assert old == UNKNOWN, f"contradiction at {(r, c)} {d}"
        edges[key] = state
        return True

    def fix(r: int, c: int, present: str) -> list[tuple[int, int]]:
        """Set `present` dirs of (r, c) present, the rest absent; return touched neighbours."""
        touched = []
        for d, (dr, dc) in DIRS.items():
            if put(r, c, d, PRESENT if d in present else ABSENT):
                touched.append((r + dr, c + dc))
        return touched

    # Seed from known tiles and obstructions.
    for r in range(h + 2):
        for c in range(w + 2):
            ch = grid[r][c]
            if ch == "#":
                fix(r, c, "")
            elif ch in SHAPES:
                fix(r, c, SHAPES[ch])

    queue = deque((r, c) for r in range(1, h + 1) for c in range(1, w + 1) if grid[r][c] == ".")
    while queue:
        r, c = queue.popleft()
        if grid[r][c] != ".":
            continue
        states = {d: get(r, c, d) for d in DIRS}
        present = [d for d, s in states.items() if s == PRESENT]
        absent = [d for d, s in states.items() if s == ABSENT]
        assert len(present) <= 2 and len(absent) <= 2, f"contradiction at {(r, c)}"
        if len(present) == 2:
            dirs = present
        elif len(absent) == 2:
            dirs = [d for d in DIRS if d not in absent]
        else:
            continue
        grid[r][c] = SHAPE_OF[frozenset(dirs)]
        for nr, nc in fix(r, c, "".join(dirs)):
            if grid[nr][nc] == ".":
                queue.append((nr, nc))

    return ["".join(row[1:-1]) for row in grid[1:-1]]


def part1(text: str) -> int:
    grid = solve_grid(text)
    return sum(
        BASE[ch] * (1 + r + 1000 * c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch in BASE
    )


def part2(text: str) -> int:
    return 0


if __name__ == "__main__":
    run(9, part1, part2)
