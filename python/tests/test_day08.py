from solutions.day08 import extend, letter, part1, part2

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


def test_letter_matches_simulation():
    s = extend("abcde", 20_000)
    assert "".join(letter("abcde", p) for p in range(len(s))) == s


def test_part2():
    assert part2(EXAMPLE) == "edebcaac"
