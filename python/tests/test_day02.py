import pytest

from solutions.day02 import part1, part2


@pytest.mark.parametrize(
    ("program", "expected"),
    [("obbvb\n", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)],
)
def test_part1(program: str, expected: int):
    assert part1(program) == expected


@pytest.mark.parametrize(
    ("program", "expected"),
    [
        ("rybryb\n", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_part2(program: str, expected: int):
    assert part2(program) == expected
