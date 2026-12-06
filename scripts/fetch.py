#!/usr/bin/env python3
"""Download an Advent of Code 2026 puzzle input to inputs/dayNN.txt.

Usage: fetch.py DAY [--force]

The session cookie handling lives in aoc_http.py and is never printed.
"""

import argparse

import aoc_http


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("day", type=int)
    ap.add_argument("--force", action="store_true", help="re-download even if cached")
    args = ap.parse_args()

    day = args.day
    out = aoc_http.ROOT / "inputs" / f"day{day:02d}.txt"
    if out.exists() and not args.force and 1 <= day <= 25:
        rel = out.relative_to(aoc_http.ROOT)
        print(f"fetch: {rel} already exists, skipping (use --force to re-download)")
        return

    aoc_http.check_day("fetch", day)
    data = aoc_http.get("fetch", day, "/input")

    out.parent.mkdir(exist_ok=True)
    out.write_bytes(data)
    lines = data.count(b"\n")
    print(f"fetch: wrote {out.relative_to(aoc_http.ROOT)} ({len(data)} bytes, {lines} lines)")


if __name__ == "__main__":
    main()
