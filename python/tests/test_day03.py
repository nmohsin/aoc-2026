import pytest

from solutions.day03 import part1, part2

EXAMPLES = [
    ("#...#\n.....\n.....\n.....\n#...#\n", 1),
    (".#..#\n.....\n.....\n.#..#\n.....\n", 1),
    (".....\n.....\n.##..\n.##..\n.....\n", 1),
    ("#.###\n.##.#\n##.##\n.#.#.\n.##.#\n", 1),
    ("#..#\n.##.\n.##.\n#..#\n", 2),
    ("#...#\n.....\n..#.#\n.....\n#.#.#\n", 2),
    ("#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#\n", 2),
    (".##..\n.##.#\n.....\n#.##.\n..##.\n", 2),
    ("#.#.#\n.....\n#.#.#\n.....\n#.#.#\n", 5),
    ("#####\n#####\n#####\n#####\n#####\n", 30),
]


@pytest.mark.parametrize(("grid", "expected"), EXAMPLES)
def test_part1(grid: str, expected: int):
    assert part1(grid) == expected


@pytest.mark.skip(reason="TODO: add example + expected answer")
def test_part2():
    assert part2(EXAMPLES[0][0]) == 0
