# Advent of Code 2026

Nadeem is an experienced competitive programmer solving AoC 2026 with Claude as an assistant.
The point is to explore working *with* AI, so Nadeem leads on the thinking and Claude leads on the implementation.

## Daily workflow

1. **Nadeem gives the idea first.** Wait for Nadeem's solution idea or formulation. Don't jump to a solution.
   Clarifying questions are fine. Give solution hints only when Nadeem asks for them.
2. **Plan, then wait.** Propose an implementation plan covering data structures, complexity and
   language-specific notes. Wait for approval before writing the solution.
3. **Example test first.** Before running on the real input, add the puzzle's example input and expected
   answer as a unit test (fill in the skipped stub from `make new`) and make it pass.
4. **Run on the real input.** Use `make run-<lang> DAY=NN` and report the answer. **Never submit answers**
   on Nadeem's behalf.
5. **Lint (`make lint`), then commit locally after each part,** e.g. `day 03 part 1 (go)`. **Never push, and never add a remote,**
   unless Nadeem says so.
6. **After each day,** write `notes/dayNN.md` from `notes/TEMPLATE.md`: a general log of what happened in the
   session, what helped, what didn't, and any workflow changes, for Nadeem to edit. Add it to `notes/README.md`.
   **Never write blog content.** `blog/` holds Nadeem's personal posts, written whenever he likes (not daily),
   as `YYYY-MM-DD-slug.md`. Don't create or fill them unless he asks, and even then leave the body to him.

Nadeem decides the formulation and the style. Follow the style preferences below.
Nadeem chooses the language each day. **The default is Python.**

## Inputs

- Puzzle inputs live in `inputs/dayNN.txt`. The whole `inputs/` folder is gitignored.
- Never commit an input, print one in full, or send one anywhere (no web tools, no pastes).
  A few lines or summary stats are fine when debugging.
- `make fetch` reads the session cookie from `~/.config/aoc/session`. Never read that file aloud, print it or copy it.

## Make targets

| Command | What it does |
|---|---|
| `make fetch DAY=N [FORCE=1]` | Downloads `inputs/dayNN.txt`. Skips the download if the file is already there, and refuses before the puzzle unlocks (midnight US Eastern). |
| `make new DAY=N LANG=py\|go\|java` | Scaffolds a solution and a test stub with skipped tests. The default language is py. |
| `make test` | Runs every test suite (pytest, go test, Gradle/JUnit 5). Use `test-py`, `test-go` or `test-java` for one. |
| `make lint` | Lints every language: ruff check + format (Python), go vet + gofmt (Go), `javac -Xlint:all -Werror` (Java). Use `lint-py`, `lint-go` or `lint-java` for one. Run it before committing. |
| `make run DAY=N` | Runs the day in every language. Use `run-py`, `run-go` or `run-java` for one. Add `INPUT=path` to use another file. The last nonzero answer is copied to the clipboard. |

Toolchains are pinned in `mise.toml` (Python, Go, Java 25 Temurin, uv) and the Makefile calls them through `mise exec`.
In a non-interactive shell, prefix bare commands with `mise x --`.
Don't use `ls` in scripts or tools: it's aliased to `eza`, which hangs non-interactively. Use `command ls` or `find` instead.

## Layout

```
inputs/dayNN.txt                       gitignored puzzle inputs
scripts/fetch.py, new.py, clip.py      behind make fetch / new / run (clipboard)
notes/dayNN.md                         session log (Claude writes; Nadeem edits)
blog/YYYY-MM-DD-slug.md                Nadeem's own posts, ad hoc (Claude never writes the content)
python/  aoc/ (parse.py: read_input, ints; run.py: run())   solutions/dayNN.py   tests/test_dayNN.py
go/      aoc/ (ReadInput, Ints)                      dayNN/main.go + main_test.go
java/    src/main/java/aoc/{Aoc,DayNN}.java      src/test/java/aoc/DayNNTest.java
```

Each solution exposes `part1(text)` and `part2(text)` (`Part1` and `Part2` in Go) that take the raw input
text, so tests can pass the example inline. When main gets a path argument it reads that file.
Otherwise it reads `inputs/dayNN.txt`.
Put reusable helpers in the language's `aoc` package, but only once a second day needs them.

## Style preferences

<!-- Nadeem: add preferences here; Claude follows them. -->
