"""Day 06: Obscured Airfield."""

from collections import defaultdict

from aoc.run import run

Graph = dict[int, set[int]]


def parse(text: str) -> Graph:
    # Lines list edges one way only, so add both directions.
    adj: Graph = defaultdict(set)
    for line in text.split():
        node, rest = line.split("-")
        for other in rest.split(","):
            adj[int(node)].add(int(other))
            adj[int(other)].add(int(node))
    return dict(adj)


def part1(text: str) -> int:
    adj = parse(text)
    # Peel the outer ring (corners have degree 2, sides 3) until one node is left.
    while len(adj) > 1:
        ring = {v for v, ns in adj.items() if len(ns) < 4}
        for v in ring:
            for n in adj.pop(v):
                if n not in ring:
                    adj[n].discard(v)
    (middle,) = adj
    return middle


Pos = tuple[int, int]
TARGETS: dict[int, Pos] = {1: (47, 30), 2: (29, 59), 3: (56, 35)}


def label(adj: Graph, corner: int, right: int) -> dict[int, Pos]:
    """Lay out the grid with `corner` at (0, 0) and `right` at (0, 1)."""
    row = [corner, right]
    while len(adj[row[-1]]) == 3:  # walk the side until the next corner
        row.append(next(n for n in adj[row[-1]] if len(adj[n]) < 4 and n != row[-2]))
    pos = {v: (0, c) for c, v in enumerate(row)}
    r = 0
    while len(pos) < len(adj):
        # Each node in a labeled row has exactly one unlabeled neighbour: the one below.
        r += 1
        row = [next(n for n in adj[v] if n not in pos) for v in row]
        pos.update({v: (r, c) for c, v in enumerate(row)})
    return pos


def part2(text: str, targets: dict[int, Pos] = TARGETS, query: int = 2026) -> str:
    adj = parse(text)
    corners = [v for v, ns in adj.items() if len(ns) == 2]
    # 4 corners x 2 directions = the 8 rotations/flips; keep the one matching all targets.
    for corner in corners:
        for right in adj[corner]:
            pos = label(adj, corner, right)
            (r1, c1), (t1, u1) = pos[1], targets[1]
            dr, dc = t1 - r1, u1 - c1
            if all((pos[v][0] + dr, pos[v][1] + dc) == t for v, t in targets.items()):
                r, c = pos[query]
                return f"{r + dr},{c + dc}"
    raise ValueError("no orientation matches the targets")


if __name__ == "__main__":
    run(6, part1, part2)
