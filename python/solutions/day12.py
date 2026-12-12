"""Day 12: Unfathomable Workshop."""

import heapq
from collections import deque
from dataclasses import dataclass

from aoc.run import run

# Doorway -> (row step, column step, facing doorway of the neighbouring room).
DOORS = {"N": (-1, 0, "S"), "E": (0, 1, "W"), "S": (1, 0, "N"), "W": (0, -1, "E")}

# Fewest steps between a room's doorways: graph[door][other]. Unreachable pairs are absent.
DoorGraph = dict[str, dict[str, int]]
Node = tuple[int, int, str]  # (row, column, door) of a room inside a block


@dataclass(frozen=True)
class Room:
    recursive: list[str]
    mundane: list[str]


def parse(text: str) -> dict[str, Room]:
    """Each room is three chunks: the `Room "x":` header, then its two diagrams."""
    chunks = [c.strip("\n").split("\n") for c in text.split("\n\n") if c.strip()]
    rooms: dict[str, Room] = {}
    for header, recursive, mundane in zip(*[iter(chunks)] * 3, strict=True):
        rooms[header[0].split('"')[1]] = Room(recursive, mundane)
    return rooms


def middles(n: int) -> dict[str, tuple[int, int]]:
    """Position of the middle doorway on each wall of an n x n square."""
    return {"N": (0, n // 2), "E": (n // 2, n - 1), "S": (n - 1, n // 2), "W": (n // 2, 0)}


def mundane_graph(grid: list[str]) -> DoorGraph:
    """Door graph of a single room deployed in mundane mode."""
    n = len(grid)
    doors = middles(n)
    graph: DoorGraph = {}
    for door, start in doors.items():
        dist = {start: 0}
        queue = deque([start])
        while queue:
            r, c = queue.popleft()
            for dr, dc, _ in DOORS.values():
                p = r + dr, c + dc
                if 0 <= p[0] < n and 0 <= p[1] < n and grid[p[0]][p[1]] == "." and p not in dist:
                    dist[p] = dist[r, c] + 1
                    queue.append(p)
        graph[door] = {d: dist[p] for d, p in doors.items() if d != door and p in dist}
    return graph


def distances(grid: list[str], graphs: dict[str, DoorGraph], start: Node) -> dict[Node, int]:
    """Dijkstra from one doorway, staying inside the block of rooms named by grid."""
    n = len(grid)
    dist: dict[Node, int] = {}
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if node in dist:
            continue
        dist[node] = d
        r, c, door = node
        for other, steps in graphs[grid[r][c]][door].items():
            heapq.heappush(heap, (d + steps, (r, c, other)))
        dr, dc, facing = DOORS[door]
        if 0 <= r + dr < n and 0 <= c + dc < n:
            heapq.heappush(heap, (d + 1, (r + dr, c + dc, facing)))
    return dist


def expand(grid: list[str], graphs: dict[str, DoorGraph]) -> DoorGraph:
    """Door graph of a whole block, given the door graph of each room in it.

    Only the middle doorway of each wall is kept, so this raises ValueError if
    any other outer doorway can reach a second one.
    """
    n = len(grid)
    doors: dict[str, Node] = {d: (r, c, d) for d, (r, c) in middles(n).items()}
    outer: set[Node] = set()
    for i in range(n):
        outer |= {(0, i, "N"), (i, n - 1, "E"), (n - 1, i, "S"), (i, 0, "W")}
    for node in outer - set(doors.values()):
        if len(outer & distances(grid, graphs, node).keys()) > 1:
            raise ValueError(f"doorway {node} has an edge but isn't in the middle of its wall")
    graph: DoorGraph = {}
    for door, start in doors.items():
        dist = distances(grid, graphs, start)
        graph[door] = {d: dist[p] for d, p in doors.items() if d != door and p in dist}
    return graph


def fewest_steps(text: str, expansions: int) -> int:
    """Fewest steps from the left to the right of T after the given recursive expansions."""
    rooms = parse(text)
    graphs = {name: mundane_graph(room.mundane) for name, room in rooms.items()}
    # One extra round: deploying T in recursive mode is itself a block of rooms.
    for _ in range(expansions + 1):
        graphs = {name: expand(room.recursive, graphs) for name, room in rooms.items()}
    return graphs["T"]["W"]["E"]


def part1(text: str) -> int:
    return fewest_steps(text, 8)


def part2(text: str) -> int:
    """The last day has no part 2."""
    return 0


if __name__ == "__main__":
    run(12, part1, part2)
