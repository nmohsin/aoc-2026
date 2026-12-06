"""Input parsing helpers."""

import re
from pathlib import Path

INPUTS = Path(__file__).resolve().parents[2] / "inputs"


def read_input(day: int) -> str:
    return (INPUTS / f"day{day:02d}.txt").read_text()


def ints(text: str) -> list[int]:
    return [int(x) for x in re.findall(r"-?\d+", text)]
