"""Shared entry point for solutions: print both answers and copy the latest real one to the clipboard."""
import shutil
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

from aoc.parse import read_input


def run(day: int, part1: Callable[[str], int], part2: Callable[[str], int]) -> None:
    text = Path(sys.argv[1]).read_text() if len(sys.argv) > 1 else read_input(day)
    answers = [part1(text), part2(text)]
    for a in answers:
        print(a)
    # Part 2 is a stub (returns 0) until it's solved, so copy the last nonzero answer.
    ready = [a for a in answers if a]
    if ready and shutil.which("pbcopy"):
        subprocess.run(["pbcopy"], input=str(ready[-1]), text=True, check=True)
        print(f"(copied {ready[-1]} to clipboard)", file=sys.stderr)
