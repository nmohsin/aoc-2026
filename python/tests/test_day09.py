import pytest

from solutions.day09 import part1, part2, solve_grid

EXAMPLE = """\
...#..
......
F...F.
L..7..
......
...#..
"""

EXAMPLE_SOLVED = """\
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
"""

SMALL = """\
F-7
|#|
L-J
"""

LARGE = """\
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""

LARGE_SOLVED = """\
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J
"""


def test_solve_grid():
    assert solve_grid(EXAMPLE) == EXAMPLE_SOLVED.splitlines()
    assert solve_grid(LARGE) == LARGE_SOLVED.splitlines()


def test_part1():
    assert part1(EXAMPLE) == 290521
    assert part1(SMALL) == 50104
    assert part1(LARGE) == 1853455


@pytest.mark.skip(reason="TODO: add example + expected answer")
def test_part2():
    assert part2(EXAMPLE) == 0
