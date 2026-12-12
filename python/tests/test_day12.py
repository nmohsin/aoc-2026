from collections import deque

import pytest

from solutions.day12 import fewest_steps, parse, part1

EXAMPLE = """\
Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""


@pytest.mark.parametrize(("expansions", "steps"), [(0, 40), (8, 19472200)])
def test_fewest_steps(expansions: int, steps: int):
    assert fewest_steps(EXAMPLE, expansions) == steps


def test_part1():
    assert part1(EXAMPLE) == 19472200


def full_map_steps(text: str, expansions: int) -> int:
    """Reference answer: BFS over the fully deployed map."""
    rooms = parse(text)
    size = len(rooms["T"].recursive)
    names = rooms["T"].recursive
    for _ in range(expansions):
        names = ["".join(rooms[c].recursive[r] for c in row) for row in names for r in range(size)]
    cells = ["".join(rooms[c].mundane[r] for c in row) for row in names for r in range(size)]
    n = len(cells)
    dist = {(r, 0): 0 for r in range(n) if cells[r][0] == "."}
    queue = deque(dist)
    while queue:
        r, c = queue.popleft()
        if c == n - 1:
            return dist[r, c]
        for p in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= p[0] < n and 0 <= p[1] < n and cells[p[0]][p[1]] == "." and p not in dist:
                dist[p] = dist[r, c] + 1
                queue.append(p)
    raise AssertionError("right side unreachable")


@pytest.mark.parametrize("expansions", [0, 1, 2])
def test_matches_full_map(expansions: int):
    assert fewest_steps(EXAMPLE, expansions) == full_map_steps(EXAMPLE, expansions)


def test_rejects_edges_on_other_doorways():
    # Every doorway of an open room connects, so the non-middle doorways of T's block do too.
    open_room = 'Room "T":\n\nTTT\nTTT\nTTT\n\n#.#\n...\n#.#\n'
    with pytest.raises(ValueError, match="middle"):
        fewest_steps(open_room, 0)
