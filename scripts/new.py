#!/usr/bin/env python3
"""Scaffold a day's solution + test stub. Usage: new.py DAY LANG (py|go|java)

Stub tests are skipped until you fill in the puzzle's example and expected answer.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PY_SOL = '''\
"""Day {n}: TODO puzzle title."""
import sys

from aoc.parse import read_input


def part1(text: str) -> int:
    return 0


def part2(text: str) -> int:
    return 0


if __name__ == "__main__":
    text = open(sys.argv[1]).read() if len(sys.argv) > 1 else read_input({d})
    print(part1(text))
    print(part2(text))
'''

PY_TEST = '''\
import pytest

from solutions.day{n} import part1, part2

EXAMPLE = """\\
TODO paste example
"""


@pytest.mark.skip(reason="TODO: add example + expected answer")
def test_part1():
    assert part1(EXAMPLE) == 0


@pytest.mark.skip(reason="TODO: add example + expected answer")
def test_part2():
    assert part2(EXAMPLE) == 0
'''

GO_SOL = '''\
// Day {n}: TODO puzzle title.
package main

import (
	"fmt"

	"aoc2026/aoc"
)

func Part1(text string) int {{
	return 0
}}

func Part2(text string) int {{
	return 0
}}

func main() {{
	text := aoc.ReadInput({d})
	fmt.Println(Part1(text))
	fmt.Println(Part2(text))
}}
'''

GO_TEST = '''\
package main

import "testing"

const example = `TODO paste example
`

func TestPart1(t *testing.T) {{
	t.Skip("TODO: add example + expected answer")
	if got, want := Part1(example), 0; got != want {{
		t.Fatalf("Part1 = %d, want %d", got, want)
	}}
}}

func TestPart2(t *testing.T) {{
	t.Skip("TODO: add example + expected answer")
	if got, want := Part2(example), 0; got != want {{
		t.Fatalf("Part2 = %d, want %d", got, want)
	}}
}}
'''

JAVA_SOL = '''\
package aoc;

/** Day {n}: TODO puzzle title. */
public final class Day{n} {{
    public static long part1(String text) {{
        return 0;
    }}

    public static long part2(String text) {{
        return 0;
    }}

    public static void main(String[] args) {{
        String text = Aoc.readInput({d}, args);
        System.out.println(part1(text));
        System.out.println(part2(text));
    }}
}}
'''

JAVA_TEST = '''\
package aoc;

import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Disabled;
import org.junit.jupiter.api.Test;

class Day{n}Test {{
    private static final String EXAMPLE = """
            TODO paste example
            """;

    @Test
    @Disabled("TODO: add example + expected answer")
    void part1() {{
        assertEquals(0, Day{n}.part1(EXAMPLE));
    }}

    @Test
    @Disabled("TODO: add example + expected answer")
    void part2() {{
        assertEquals(0, Day{n}.part2(EXAMPLE));
    }}
}}
'''


def files(lang: str, n: str) -> dict[Path, str]:
    match lang:
        case "py":
            return {
                ROOT / f"python/solutions/day{n}.py": PY_SOL,
                ROOT / f"python/tests/test_day{n}.py": PY_TEST,
            }
        case "go":
            return {
                ROOT / f"go/day{n}/main.go": GO_SOL,
                ROOT / f"go/day{n}/main_test.go": GO_TEST,
            }
        case "java":
            return {
                ROOT / f"java/src/main/java/aoc/Day{n}.java": JAVA_SOL,
                ROOT / f"java/src/test/java/aoc/Day{n}Test.java": JAVA_TEST,
            }
    sys.exit(f"new: LANG must be py, go or java, got {lang!r}")


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__.splitlines()[0])
    day, lang = int(sys.argv[1]), sys.argv[2]
    n = f"{day:02d}"
    todo = files(lang, n)
    existing = [p for p in todo if p.exists()]
    if existing:
        sys.exit("new: refusing to overwrite " + ", ".join(str(p.relative_to(ROOT)) for p in existing))
    for path, template in todo.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(template.format(n=n, d=day))
        print(f"new: created {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
