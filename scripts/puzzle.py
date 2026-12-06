#!/usr/bin/env python3
"""Print the text of an Advent of Code 2026 puzzle (part 2 too, once unlocked) to stdout.

Usage: puzzle.py DAY

Uses the same cookie handling as fetch.py, so Claude never needs to touch the cookie.
Only puzzle prose and examples are printed, never your personal input.
"""

import argparse
import html
import re

import aoc_http


def render(page: str) -> str:
    """Turn the <article> blocks of a puzzle page into plain text."""
    articles = re.findall(r"<article[^>]*>(.*?)</article>", page, re.S)
    text = "\n\n".join(articles)
    text = re.sub(r"<pre><code>", "\n---\n", text)
    text = re.sub(r"</code></pre>", "\n---\n", text)
    text = re.sub(r"</(p|h2|li|ul)>", "\n", text)
    text = re.sub(r"<[^>]+>", "", text)
    return html.unescape(text).strip()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("day", type=int)
    args = ap.parse_args()

    aoc_http.check_day("puzzle", args.day)
    page = aoc_http.get("puzzle", args.day).decode("utf-8")
    text = render(page)
    if not text:
        aoc_http.die("puzzle", "no puzzle text found in the page")
    print(text)


if __name__ == "__main__":
    main()
