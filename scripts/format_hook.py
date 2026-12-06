"""Claude Code PostToolUse hook: format the file Claude just edited or wrote.

Reads the hook's JSON from stdin and runs the language's formatter on tool_input.file_path:
ruff format for .py (from python/, like `make lint-py`), gofmt -w for .go,
google-java-format --replace for .java.
Formatting only: lint fixes such as removing unused imports could undo a half-finished edit,
so they stay in `make fmt`. Never blocks: a formatter failure is reported, not fatal.
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def command(path: Path) -> tuple[list[str], Path] | None:
    if path.suffix == ".py":
        return ["mise", "exec", "--", "uv", "run", "ruff", "format", str(path)], ROOT / "python"
    if path.suffix == ".go":
        return ["mise", "exec", "--", "gofmt", "-w", str(path)], ROOT / "go"
    if path.suffix == ".java":
        return ["mise", "exec", "--", "google-java-format", "--replace", str(path)], ROOT
    return None


def main() -> None:
    try:
        file_path = json.load(sys.stdin)["tool_input"]["file_path"]
    except json.JSONDecodeError, KeyError, TypeError:
        return
    path = Path(file_path).resolve()
    if ROOT not in path.parents or not path.is_file():
        return
    found = command(path)
    if found is None:
        return
    cmd, cwd = found
    result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        print(f"format_hook: {' '.join(cmd[3:5])} failed on {path.name}", file=sys.stderr)
        print(result.stderr.strip(), file=sys.stderr)


if __name__ == "__main__":
    main()
