import pytest

from solutions.day08 import extend, part1, part2

EXAMPLE = """\
Seed: abcde
Password start: 60
Password length: 8
"""


def test_extend_steps():
    assert extend("abcde", 6) == "abcdea"
    assert extend("abcde", 11) == "abcdeacbedc"


def test_part1():
    assert part1(EXAMPLE) == "dceacbed"


@pytest.mark.skip(reason="TODO: add example + expected answer")
def test_part2():
    assert part2(EXAMPLE) == 0
