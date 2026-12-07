from solutions.day07 import part1, part2, solve

EXAMPLE = """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""


def test_part1():
    assert part1(EXAMPLE) == "10185,13797"


# Part 2 has no example in the puzzle; this hand-made one mirrors the real input's shape.
# X only appears on the right-hand side, and the two W lines must be combined (X = Q).
# M = (10.5, 2) is a half-unit point; Q = 2M - P = (12, 2).
EXAMPLE2 = """\
A is at 10,0
B is at 11,4
M is between A and B
P is at 9,2
M is between Q and P
W is between C and X
W is between C and Q
"""


def test_part2():
    assert part2(EXAMPLE2) == "12,2"


def test_elimination_agrees_with_part1():
    x, y = solve(EXAMPLE, "SHOVEL")
    assert f"{x},{y}" == part1(EXAMPLE)
