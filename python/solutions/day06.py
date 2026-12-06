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


def part2(text: str) -> int:
    return 0


if __name__ == "__main__":
    run(6, part1, part2)
