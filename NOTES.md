# AoC 2026 notes

A running log of what it's like to solve AoC with Claude. Claude appends a 2–3 line entry after each day,
and Nadeem edits it.

<!--
Template: copy for each day.

## Day NN: <title> (<language>)
- Helped:
- Didn't help:
- Notes:
-->

## Day 01: Dusty Shed (Python)
- Helped: Nadeem's one-line idea (Counter, top/bottom three) mapped straight to code; example-first tests caught nothing but cost nothing. Checking the real input for count ties up front was cheap and removed the main risk.
- Didn't help: `make new` leaves a TODO docstring and a stub example to fill by hand; every `make test-py` reinstalls the local package, adding noise.
- Notes: Part 2 reused the same shape, so no new helpers in `aoc/` yet.
