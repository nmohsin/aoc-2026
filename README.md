# Advent of Code 2026

I've done plenty of competitive programming over the years, and mucked around with Advent of Code a fair bit too. But I've never before done contest-style problems with agentic assistance. This seemed like an odd but interesting idea for an old competitive programmer. As a bonus, this is a neat way to drive the process of setting up a dev environment on my new home machine.

## How it works

- **I bring the ideas, Claude writes the code.** For each puzzle I work out the approach and steer how it's formulated and what style the code should have. Claude (Claude Code, running on my Mac) plans the implementation and writes it, starting with tests built from the puzzle's examples.
- **Several languages.** Python is the default, with Go and Java alongside it. Part of the goal is getting these toolchains set up and trying them out on real problems. I'm also considering tossing in random languages that pique my interest, just for the heck of it.
- **My own pace.** I'm catching up on the days I missed, then following the release schedule from there. No leaderboard chasing.
- **A test bed for workflows.** I haven't used Claude Desktop directly very often, so this is also a way to test that out and see if I should switch to that.

[`notes/`](notes/) has dated session logs of how each day went, and [`blog/`](blog/) has the occasional post from me when something is worth writing about.

Puzzle inputs and answers are not in this repo, per Advent of Code's request.

## Usage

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
