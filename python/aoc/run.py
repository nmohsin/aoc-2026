"""Shared entry point for solutions: print both answers."""

import sys
from collections.abc import Callable
from pathlib import Path

from aoc.parse import read_input


def run(day: int, part1: Callable[[str], int | str], part2: Callable[[str], int | str]) -> None:
    text = Path(sys.argv[1]).read_text() if len(sys.argv) > 1 else read_input(day)
    print(part1(text))
    print(part2(text))
