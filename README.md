# Advent of Code 2026

Solutions in Python, Go and Java. Toolchains are pinned in `mise.toml`.

- `mise install` — install pinned toolchains
- `make test` — run all three test suites
- `make run DAY=NN` — run day NN in all languages against `inputs/dayNN.txt`
- `make run-py|run-go|run-java DAY=NN [INPUT=path]` — one language

Puzzle inputs go in `inputs/dayNN.txt` (gitignored, never committed).

Layout: `python/solutions/dayNN.py` (+ `python/aoc/` helpers), `go/dayNN/` (+ `go/aoc/`),
`java/src/main/java/aoc/DayNN.java` (+ `Aoc`, `Grid`).
