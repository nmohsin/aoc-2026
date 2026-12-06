# Advent of Code 2026. Toolchains come from mise.toml (run `mise install` once).
# Usage: make test | make fetch DAY=3 | make new DAY=3 LANG=py | make run DAY=03 | make run-py DAY=03 INPUT=path
DAY ?= 00
# LANG (py|go|java) is for make new; it defaults to py (an env locale LANG is ignored).
FORCE ?=
INPUT ?= $(CURDIR)/inputs/day$(DD).txt
MISE := mise exec --
# pipefail so a failing solution isn't masked by the clipboard filter.
SHELL := /bin/bash
.SHELLFLAGS := -o pipefail -c
CLIP := $(MISE) python $(CURDIR)/scripts/clip.py

.PHONY: lint lint-py lint-go lint-java testtest-py test-go test-java run run-py run-go run-java fetch new

# Day number as an integer (03 -> 3) and as two digits (3 -> 03) for file names.
N = $(shell expr $(DAY) + 0)
DD = $(shell printf '%02d' $(N))

lint: lint-py lint-go lint-java

lint-py:
	cd python && $(MISE) uv run ruff check . && $(MISE) uv run ruff format --check . && $(MISE) uv run pyright

# gofmt -l exits 0 even when files need formatting, so fail if it prints anything.
lint-go:
	cd go && $(MISE) go vet ./... && test -z "$$($(MISE) gofmt -l .)"

# build.gradle.kts compiles with -Xlint:all -Werror, so compiling is the lint.
lint-java:
	cd java && $(MISE) ./gradlew compileJava compileTestJava --console=plain -q

test: test-py test-go test-java

test-py:
	cd python && $(MISE) uv run pytest -q

test-go:
	cd go && $(MISE) go test ./...

test-java:
	cd java && $(MISE) ./gradlew test --console=plain

run: run-py run-go run-java

run-py:
	@cd python && $(MISE) uv run python -m solutions.day$(DD) $(INPUT) | $(CLIP)

run-go:
	@cd go && $(MISE) go run ./day$(DD) $(INPUT) | $(CLIP)

run-java:
	@cd java && $(MISE) ./gradlew run -q --console=plain -Pday=$(DD) -Pinput=$(INPUT) | $(CLIP)

# Download inputs/dayNN.txt (cached; FORCE=1 to re-download). Cookie: ~/.config/aoc/session
fetch:
	@$(MISE) python scripts/fetch.py $(N) $(if $(FORCE),--force)

# Scaffold a solution + skipped test stub: make new DAY=NN LANG=py|go|java
new:
	@$(MISE) python scripts/new.py $(N) $(if $(filter py go java,$(LANG)),$(LANG),py)
