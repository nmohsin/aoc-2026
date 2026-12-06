"""Shared adventofcode.com access for the scripts: unlock check, session cookie, HTTP GET.

The session cookie is read from ~/.config/aoc/session and is never printed.
An optional User-Agent is read from ~/.config/aoc/user-agent.
"""

import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

YEAR = 2026
ROOT = Path(__file__).resolve().parent.parent
CONFIG = Path.home() / ".config" / "aoc"
DEFAULT_UA = "aoc-2026 fetcher (urllib)"
EASTERN = ZoneInfo("America/New_York")


def die(tool: str, msg: str) -> None:
    print(f"{tool}: {msg}", file=sys.stderr)
    sys.exit(1)


def check_day(tool: str, day: int) -> None:
    if not 1 <= day <= 25:
        die(tool, f"day must be 1-25, got {day}")
    now = datetime.now(EASTERN)
    unlock = datetime(YEAR, 12, day, tzinfo=EASTERN)
    if now < unlock:
        wait = str(unlock - now).split(".")[0]
        die(tool, f"day {day} unlocks at {unlock:%Y-%m-%d %H:%M %Z} (in {wait}); not fetching")


def get(tool: str, day: int, path: str = "") -> bytes:
    """GET https://adventofcode.com/YEAR/day/DAY[/path] with the saved session cookie."""
    cookie_file = CONFIG / "session"
    if not cookie_file.is_file():
        die(
            tool,
            f"no session cookie: create {cookie_file} containing your adventofcode.com "
            "'session' cookie value (from browser dev tools), then retry",
        )
    session = cookie_file.read_text().strip()
    if not session:
        die(tool, f"{cookie_file} is empty")

    ua_file = CONFIG / "user-agent"
    ua = (ua_file.read_text().strip() if ua_file.is_file() else "") or DEFAULT_UA

    url = f"https://adventofcode.com/{YEAR}/day/{day}{path}"
    req = urllib.request.Request(url, headers={"Cookie": f"session={session}", "User-Agent": ua})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.read()
    except urllib.error.HTTPError as e:
        hints = {
            400: "bad request - the session cookie is probably invalid or expired; "
            "refresh ~/.config/aoc/session",
            404: "not found - the puzzle isn't available yet, or the day/year is wrong",
            500: "server error - the session cookie may be invalid/expired, "
            "or AoC is having trouble; retry later",
        }
        die(tool, f"HTTP {e.code} for {url}: {hints.get(e.code, e.reason)}")
    except urllib.error.URLError as e:
        die(tool, f"network error fetching {url}: {e.reason}")
    raise AssertionError("unreachable")
