import pytest

from solutions.day04 import min_period, part1, part2

EXAMPLE = """\
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""


@pytest.mark.parametrize(
    ("barcode", "expected"),
    [
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
    ],
)
def test_min_period(barcode: str, expected: int):
    assert min_period(barcode) == expected


def test_part1():
    assert part1(EXAMPLE) == 16


@pytest.mark.skip(reason="TODO: add example + expected answer")
def test_part2():
    assert part2(EXAMPLE) == 0
