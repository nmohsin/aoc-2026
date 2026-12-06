# Advent of Code 2026

Solutions in Python, Go and Java. Toolchains are pinned in `mise.toml`.

- `mise install` — install pinned toolchains
- `make fetch DAY=N [FORCE=1]` — download input (cookie in `~/.config/aoc/session`, optional `~/.config/aoc/user-agent`)
- `make puzzle DAY=N` — print the puzzle text (prose and examples)
- `make lint` — ruff + pyright, go vet + gofmt, javac -Xlint; `make hooks` installs the pre-commit hook
- `make help` — list all targets
- `make new DAY=N LANG=py|go|java` — scaffold a solution + skipped test stub
- `make test` — run all three test suites
- `make run DAY=NN` — run day NN in all languages against `inputs/dayNN.txt`
- `make run-py|run-go|run-java DAY=NN [INPUT=path]` — one language

Puzzle inputs go in `inputs/dayNN.txt` (gitignored, never committed).

Layout: `python/solutions/dayNN.py` (+ `python/aoc/` helpers), `go/dayNN/` (+ `go/aoc/`),
`java/src/main/java/aoc/DayNN.java` (+ `Aoc`).

See CLAUDE.md for the working agreement with Claude, [`notes/`](notes/) for the per-day session log and
[`blog/`](blog/) for personal write-ups.
