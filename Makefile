# Advent of Code 2026. Toolchains come from mise.toml (run `mise install` once).
# Usage: make test | make run DAY=03 | make run-py DAY=03 INPUT=path
DAY ?= 00
INPUT ?= $(CURDIR)/inputs/day$(DAY).txt
MISE := mise exec --

.PHONY: test test-py test-go test-java run run-py run-go run-java

test: test-py test-go test-java

test-py:
	cd python && $(MISE) uv run pytest -q

test-go:
	cd go && $(MISE) go test ./...

test-java:
	cd java && $(MISE) ./gradlew test --console=plain

run: run-py run-go run-java

run-py:
	@cd python && $(MISE) uv run python -m solutions.day$(DAY) $(INPUT)

run-go:
	@cd go && $(MISE) go run ./day$(DAY) $(INPUT)

run-java:
	@cd java && $(MISE) ./gradlew run -q --console=plain -Pday=$(DAY) -Pinput=$(INPUT)
