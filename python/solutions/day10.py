"""Day 10: Icy Expanse."""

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


def part2(text: str) -> int:
    return 0


if __name__ == "__main__":
    run(10, part1, part2)
