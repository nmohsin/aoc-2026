#!/usr/bin/env python3
"""Pass stdin through to stdout, then copy the last nonzero answer line to the clipboard (macOS pbcopy)."""
import shutil
import subprocess
import sys

lines = []
for line in sys.stdin:
    sys.stdout.write(line)
    lines.append(line.strip())
ready = [s for s in lines if s and s != "0"]
if ready and shutil.which("pbcopy"):
    subprocess.run(["pbcopy"], input=ready[-1], text=True, check=True)
    print(f"(copied {ready[-1]} to clipboard)", file=sys.stderr)
