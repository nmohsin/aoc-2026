# Day 01: Dusty Shed

**Languages:** Python, then Go and Java

## What happened
- Nadeem's idea was one line: count each ID in a dictionary, take the three most frequent, multiply them.
  Part 2 was the same with the three least frequent.
- Claude fetched the puzzle text, posted a plan, and checked the real input for ties at the cutoff
  (none, so the answer is unambiguous). Example tests came first (186276 and 193050), then the solution.
- Python was done first. After that Nadeem asked for Go and Java versions, which gave the same answers.
  All three share the same shape: count the IDs, rank them, take the first or last three.
- Nothing was submitted by Claude.

## What helped
- A precise one-line idea from Nadeem mapped straight to code with no back and forth.
- Checking the real input for ties up front was cheap and removed the main risk.
- Example-first tests cost almost nothing and gave a quick check before the real input.

## What didn't
- `make new` left a TODO docstring and a stub example to fill by hand.
- Claude's first Part 2 used `key=counts.get`, which Pylance rejected as a type error. Ruff couldn't see
  it, so pyright was added to the lint step.

## Workflow and tooling changes
- `make run-*` copies the latest nonzero answer to the clipboard (`scripts/clip.py`).
- `make lint` covers all three languages: ruff and pyright, go vet and gofmt, `javac -Xlint:all -Werror`.
- A shared `run()` helper for Python solutions replaced the unclosed `open()` in the template.
- Empty `Grid` placeholders were removed in all three languages. Add one when a puzzle needs it.
- `.vscode/settings.json` points Pylance at `python/.venv` (the file is gitignored).
- Retro follow-ups: `make puzzle` prints the puzzle text so Claude never handles the cookie; a pre-commit hook
  (`make hooks`) runs lint, tests and a scaffold check; `CLAUDE.md` was trimmed to conventions the environment
  can't show (the Make table and layout tree moved to `make help`).
