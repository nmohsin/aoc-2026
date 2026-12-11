import random

from solutions.day11 import (
    execute,
    parse,
    part1,
    part2,
    preimage_intervals,
    preimage_points,
)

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


EXPECTED_IDS = [412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
                448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
                478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507]  # fmt: skip


def expand(ivs):
    return [v for lo, hi in ivs for v in range(lo, hi + 1)]


def test_preimage_points():
    prog = parse(EXAMPLE)
    ids = preimage_points(prog, 2026)
    assert sorted(ids) == EXPECTED_IDS
    assert all(execute(prog, s) == 2026 for s in ids)


def test_preimage_intervals():
    assert expand(preimage_intervals(parse(EXAMPLE), 2026)) == EXPECTED_IDS


def random_program(rng, n):
    lines = []
    for _ in range(n):
        x = rng.randint(-20, 20)
        line = f"acc = acc + {x}" if rng.random() < 0.5 else f"acc = {x} - acc"
        if rng.random() < 0.7:
            line += f" if acc {rng.choice('<>')} {rng.randint(-15, 15)}"
        lines.append(line)
    return "\n".join(lines)


def test_intervals_match_points_randomized():
    rng = random.Random(11)
    for _ in range(300):
        prog = parse(random_program(rng, rng.randint(1, 12)))
        target = rng.randint(-20, 20)
        assert expand(preimage_intervals(prog, target)) == sorted(preimage_points(prog, target))


def test_part2():
    assert part2(EXAMPLE) == 40
