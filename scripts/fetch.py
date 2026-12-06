#!/usr/bin/env python3
"""Download an Advent of Code 2026 puzzle input to inputs/dayNN.txt.

Usage: fetch.py DAY [--force]

The session cookie is read from ~/.config/aoc/session and is never printed.
An optional User-Agent is read from ~/.config/aoc/user-agent.
"""
import argparse
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

YEAR = 2026
ROOT = Path(__file__).resolve().parent.parent
CONFIG = Path.home() / ".config" / "aoc"
DEFAULT_UA = "aoc-2026 input fetcher (urllib)"
EASTERN = ZoneInfo("America/New_York")


def die(msg: str) -> None:
    print(f"fetch: {msg}", file=sys.stderr)
    sys.exit(1)


def unlock_time(day: int) -> datetime:
    return datetime(YEAR, 12, day, tzinfo=EASTERN)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("day", type=int)
    ap.add_argument("--force", action="store_true", help="re-download even if cached")
    args = ap.parse_args()

    day = args.day
    if not 1 <= day <= 25:
        die(f"day must be 1-25, got {day}")

    out = ROOT / "inputs" / f"day{day:02d}.txt"
    if out.exists() and not args.force:
        print(f"fetch: {out.relative_to(ROOT)} already exists, skipping (use --force to re-download)")
        return

    now = datetime.now(EASTERN)
    unlock = unlock_time(day)
    if now < unlock:
        die(f"day {day} unlocks at {unlock:%Y-%m-%d %H:%M %Z} (in {str(unlock - now).split(".")[0]}); not fetching")

    cookie_file = CONFIG / "session"
    if not cookie_file.is_file():
        die(f"no session cookie: create {cookie_file} containing your adventofcode.com "
            "'session' cookie value (from browser dev tools), then retry")
    session = cookie_file.read_text().strip()
    if not session:
        die(f"{cookie_file} is empty")

    ua_file = CONFIG / "user-agent"
    ua = ua_file.read_text().strip() if ua_file.is_file() else ""
    ua = ua or DEFAULT_UA

    url = f"https://adventofcode.com/{YEAR}/day/{day}/input"
    req = urllib.request.Request(url, headers={"Cookie": f"session={session}", "User-Agent": ua})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read()
    except urllib.error.HTTPError as e:
        hints = {
            400: "bad request - the session cookie is probably invalid or expired; refresh ~/.config/aoc/session",
            404: "not found - the puzzle isn't available yet, or the day/year is wrong",
            500: "server error - the session cookie may be invalid/expired, or AoC is having trouble; retry later",
        }
        die(f"HTTP {e.code} for {url}: {hints.get(e.code, e.reason)}")
    except urllib.error.URLError as e:
        die(f"network error fetching {url}: {e.reason}")

    out.parent.mkdir(exist_ok=True)
    out.write_bytes(data)
    lines = data.count(b"\n")
    print(f"fetch: wrote {out.relative_to(ROOT)} ({len(data)} bytes, {lines} lines)")


if __name__ == "__main__":
    main()
