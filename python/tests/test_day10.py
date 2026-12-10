import pytest

from solutions.day10 import min_moves, part1, part2

REGION_1 = """\
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################
"""

REGION_2 = """\
#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################
"""

REGION_3 = """\
#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""

EXAMPLE = "\n".join([REGION_1, REGION_2, REGION_3])


@pytest.mark.parametrize(("region", "expected"), [(REGION_1, 28), (REGION_2, 36), (REGION_3, 48)])
def test_min_moves(region: str, expected: int):
    assert min_moves(region) == expected


def test_part1():
    assert part1(EXAMPLE) == 48384


@pytest.mark.skip(reason="TODO: add example + expected answer")
def test_part2():
    assert part2(EXAMPLE) == 0
