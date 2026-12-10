"""Day 10: Icy Expanse."""

import heapq
import math
from collections import deque

from aoc.run import run

INF = math.inf


def bfs(grid: list[str], start: tuple[int, int]) -> dict[tuple[int, int], int]:
    """Distances from start to every reachable non-'#' cell (robots ignored)."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if (
                0 <= nr < len(grid)
                and 0 <= nc < len(grid[nr])
                and grid[nr][nc] != "#"
                and (nr, nc) not in dist
            ):
                dist[nr, nc] = dist[r, c] + 1
                queue.append((nr, nc))
    return dist


def min_moves(region: str) -> int:
    """Min-cost assignment of robots to shelters, via bitmask DP over shelters.

    Collisions are ignored: by an exchange argument, a min-cost matching
    can always be executed with sequential moves at the same total cost.
    """
    grid = region.strip("\n").splitlines()
    cells = [(r, c) for r, row in enumerate(grid) for c in range(len(row))]
    robots = [p for p in cells if grid[p[0]][p[1]] == "@"]
    shelters = [p for p in cells if grid[p[0]][p[1]] == "S"]
    n = len(robots)
    assert n == len(shelters), "robot and shelter counts differ"

    dist = []
    for robot in robots:
        reach = bfs(grid, robot)
        dist.append([reach.get(s, INF) for s in shelters])

    # best[m]: min cost to send robots 0..popcount(m)-1 to the shelters in m.
    best = [INF] * (1 << n)
    best[0] = 0
    for m in range(1 << n):
        if best[m] == INF:
            continue
        row = dist[m.bit_count()] if m.bit_count() < n else []
        for s, d in enumerate(row):
            if not m >> s & 1:
                nm = m | 1 << s
                best[nm] = min(best[nm], best[m] + d)

    answer = best[-1]
    assert answer != INF, "some robot cannot reach a shelter"
    return int(answer)


def part1(text: str) -> int:
    return math.prod(min_moves(region) for region in text.strip().split("\n\n"))


def broadcast_moves(region: str) -> int:
    """Fewest broadcast instructions until every robot sits on a shelter.

    Each robot is sealed in its own compartment with one shelter, so robots
    never interact. A* over the tuple of robot positions, with heuristic
    max over robots of distance to shelter (admissible: one instruction
    moves each robot at most one step).
    """
    grid = region.strip("\n").splitlines()
    cells = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch != "#"]
    index = {p: i for i, p in enumerate(cells)}
    steps = ((-1, 0), (1, 0), (0, -1), (0, 1))
    move = [[index.get((r + dr, c + dc), index[r, c]) for r, c in cells] for dr, dc in steps]

    # h[i]: distance from cell i to the nearest shelter (its compartment's own).
    h = [INF] * len(cells)
    queue = deque(i for i, (r, c) in enumerate(cells) if grid[r][c] == "S")
    for i in queue:
        h[i] = 0
    while queue:
        i = queue.popleft()
        for table in move:
            j = table[i]
            if h[j] == INF:
                h[j] = h[i] + 1
                queue.append(j)

    start = tuple(i for i, (r, c) in enumerate(cells) if grid[r][c] == "@")
    assert all(h[i] != INF for i in start), "some robot cannot reach a shelter"

    best = {start: 0}
    heap = [(max(h[i] for i in start), 0, start)]
    while heap:
        f, g, state = heapq.heappop(heap)
        if g > best[state]:
            continue
        if f == g:  # heuristic is 0: every robot is on its shelter
            return g
        for table in move:
            nxt = tuple(table[i] for i in state)
            if g + 1 < best.get(nxt, INF):
                best[nxt] = g + 1
                heapq.heappush(heap, (g + 1 + max(h[i] for i in nxt), g + 1, nxt))
    raise AssertionError("no instruction sequence shelters every robot")


def part2(text: str) -> int:
    return math.prod(broadcast_moves(region) for region in text.strip().split("\n\n"))


if __name__ == "__main__":
    run(10, part1, part2)
