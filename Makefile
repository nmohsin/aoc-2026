# Advent of Code 2026. Toolchains come from mise.toml (run `mise install` once, then `make hooks`).
# `make help` lists the targets.
DAY ?= 00
# LANG (py|go|java) is for make new; it defaults to py (an env locale LANG is ignored).
FORCE ?=
INPUT ?= $(CURDIR)/inputs/day$(DD).txt
MISE := mise exec --
# pipefail so a failing solution isn't masked by the clipboard filter.
SHELL := /bin/bash
.SHELLFLAGS := -o pipefail -c
CLIP := $(MISE) python $(CURDIR)/scripts/clip.py

.PHONY: help hooks check-scaffold lint lint-py lint-go lint-java test test-py test-go test-java run run-py run-go run-java fetch puzzle new

# Day number as an integer (03 -> 3) and as two digits (3 -> 03) for file names.
N = $(shell expr $(DAY) + 0)
DD = $(shell printf '%02d' $(N))

help: ## List the targets
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | sed -E 's/^([a-z-]+):.*## (.*)/  make \1\t\2/'
	@echo "Variables: DAY=N  LANG=py|go|java (new)  INPUT=path (run)  FORCE=1 (fetch)"

hooks: ## Install the git pre-commit hook (runs lint + test + scaffold check)
	git config core.hooksPath scripts/hooks

check-scaffold: ## Scaffold a throwaway day in every language and check it lints clean
	@$(MISE) bash scripts/check_scaffold.sh

JAVA_SRC = $(shell find java/src -name '*.java')

fmt: ## Format and auto-fix: ruff format + ruff check --fix, gofmt -w, google-java-format
	cd python && $(MISE) uv run ruff check --fix . ../scripts && $(MISE) uv run ruff format . ../scripts
	cd go && $(MISE) gofmt -w .
	$(MISE) google-java-format --replace $(JAVA_SRC)

lint: lint-py lint-go lint-java ## Lint all languages

lint-py: ## ruff + pyright (python/ and scripts/)
	cd python && $(MISE) uv run ruff check . ../scripts && $(MISE) uv run ruff format --check . ../scripts && $(MISE) uv run pyright

# gofmt -l exits 0 even when files need formatting, so fail if it prints anything.
lint-go: ## go vet + gofmt
	cd go && $(MISE) go vet ./... && test -z "$$($(MISE) gofmt -l .)"

# build.gradle.kts compiles with -Xlint:all -Werror, so compiling is the lint.
lint-java: ## javac -Xlint:all -Werror + google-java-format check
	$(MISE) google-java-format --dry-run --set-exit-if-changed $(JAVA_SRC)
	cd java && $(MISE) ./gradlew compileJava compileTestJava --console=plain -q

test: test-py test-go test-java ## Run all test suites

test-py:
	cd python && $(MISE) uv run pytest -q

test-go:
	cd go && $(MISE) go test ./...

test-java:
	cd java && $(MISE) ./gradlew test --console=plain

run: run-py run-go run-java ## Run DAY in every language (last nonzero answer goes to the clipboard)

run-py:
	@cd python && $(MISE) uv run python -m solutions.day$(DD) $(INPUT) | $(CLIP)

run-go:
	@cd go && $(MISE) go run ./day$(DD) $(INPUT) | $(CLIP)

run-java:
	@cd java && $(MISE) ./gradlew run -q --console=plain -Pday=$(DD) -Pinput=$(INPUT) | $(CLIP)

fetch: ## Download inputs/dayNN.txt (cached; FORCE=1 to re-download)
	@$(MISE) python scripts/fetch.py $(N) $(if $(FORCE),--force)

puzzle: ## Print the puzzle text for DAY (prose and examples only; no cookie handling by Claude)
	@$(MISE) python scripts/puzzle.py $(N)

new: ## Scaffold a solution + skipped test stub (LANG=py|go|java)
	@$(MISE) python scripts/new.py $(N) $(if $(filter py go java,$(LANG)),$(LANG),py)
