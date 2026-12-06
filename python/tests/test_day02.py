import pytest

from solutions.day02 import part1, part2

EXAMPLE = """\
obbvb
"""


@pytest.mark.parametrize(
    ("program", "expected"),
    [("obbvb\n", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)],
)
def test_part1(program: str, expected: int):
    assert part1(program) == expected


@pytest.mark.skip(reason="TODO: add example + expected answer")
def test_part2():
    assert part2(EXAMPLE) == 0
