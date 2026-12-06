import pytest

from solutions.day06 import part1, part2

EXAMPLE = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


def test_part1():
    assert part1(EXAMPLE) == 6


@pytest.mark.skip(reason="TODO: add example + expected answer")
def test_part2():
    assert part2(EXAMPLE) == 0
