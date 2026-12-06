#!/bin/bash
# Scaffold a throwaway day (98) in every language, lint it, and remove it again.
# Catches `make new` templates that drift from the lint rules.
set -euo pipefail
cd "$(dirname "$0")/.."
CLEAN=(python/solutions/day98.py python/tests/test_day98.py go/day98 \
  java/src/main/java/aoc/Day98.java java/src/test/java/aoc/Day98Test.java)
cleanup() { rm -rf "${CLEAN[@]}"; }
trap cleanup EXIT
for lang in py go java; do python scripts/new.py 98 "$lang" >/dev/null; done
make lint >/dev/null
echo "check-scaffold: freshly scaffolded day lints clean in py, go and java"
