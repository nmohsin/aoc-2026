import pytest

from solutions.day11 import part1, part2

EXAMPLE = """\
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""


def test_part1():
    assert part1(EXAMPLE) == 3545


@pytest.mark.skip(reason="TODO: add example + expected answer")
def test_part2():
    assert part2(EXAMPLE) == 0
