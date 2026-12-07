# Advent of Code 2026

Nadeem is an experienced competitive programmer solving AoC 2026 with Claude as an assistant.
The point is to explore working *with* AI, so Nadeem leads on the thinking and Claude leads on the implementation.
`make help` lists every command.

## Daily workflow

1. **Nadeem gives the idea first.** Wait for his solution idea or formulation. Clarifying questions are fine;
   give solution hints only when he asks. Read the puzzle with `make puzzle DAY=N` only after he has shared his idea.
2. **Plan, then wait.** Propose an implementation plan covering data structures, complexity and
   language-specific notes. Wait for approval before writing the solution.
3. **Example test first.** Add the puzzle's example input and expected answer as a unit test (fill in the
   skipped stub from `make new`) and make it pass before running on the real input.
4. **Run on the real input** with `make run-<lang> DAY=NN` and report the answer. Nadeem submits answers himself.
5. **Commit locally after each part,** e.g. `day 03 part 1 (go)`. The pre-commit hook (`make hooks`, once per clone)
   runs lint, tests and the scaffold check; it only checks and never edits staged files. Run `make fmt` first
   (ruff format + safe ruff fixes, gofmt, google-java-format). Once Nadeem declares a day's
   problem done, push that day's commits (and any earlier unpushed ones) to `origin main` without asking again,
   after checking the unpushed diff has no `inputs/` files and no real-input answers. Never force-push or add a
   remote without him.
6. **At the end of each session,** write `notes/YYYY-MM-DD.md` from `notes/TEMPLATE.md`: a log of the important
   events (ideas, results, mistakes, workflow changes, side questions), as raw material for Nadeem's blog.
   If the date's file exists, append to it. Add new files to `notes/README.md`.
   `blog/` holds Nadeem's own posts, which he writes whenever he likes; leave its content to him.

Nadeem decides the formulation, the style and the language each day. **The default language is Python.**

## Inputs

- Puzzle inputs live in `inputs/dayNN.txt` (gitignored). Keep them out of commits, full printouts and
  anything sent elsewhere (no web tools, no pastes). A few lines or summary stats are fine when debugging.
- The repo is public. Never write real-input answers or stats from the input (counts, sizes) into
  committed files such as `notes/` or `blog/`. Example answers from the puzzle text are fine.
- `make fetch` and `make puzzle` handle the session cookie (`~/.config/aoc/session`) inside the scripts.
  Leave that file alone: don't read, print or copy it. If a fetch fails with 400/500, ask Nadeem to recopy it.

## Conventions

- Toolchains are pinned in `mise.toml`; the Makefile calls them through `mise exec`. In a non-interactive
  shell, prefix bare commands with `mise x --`.
- `ls` is aliased to `eza` and hangs non-interactively. Use `command ls` or `find`.
- Each solution exposes `part1(text)` and `part2(text)` (`Part1` and `Part2` in Go) taking the raw input text,
  so tests can pass the example inline. `main` reads the path argument if given, else `inputs/dayNN.txt`.
- Put reusable helpers in the language's `aoc` package once a second day needs them.
- Edit config and scripts with the edit tool; long shell heredocs with embedded scripts can be blocked.
- A Claude Code hook (`.claude/settings.json` → `scripts/format_hook.py`) formats each .py/.go/.java file after an
  Edit or Write. It only formats; lint fixes stay in `make fmt`. Files written via the shell aren't covered.
