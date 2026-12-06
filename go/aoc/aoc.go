// Package aoc holds shared helpers for Advent of Code solutions.
package aoc

import (
	"fmt"
	"os"
	"path/filepath"
	"regexp"
	"runtime"
	"strconv"
)

// InputPath returns the path to inputs/dayNN.txt at the repo root.
func InputPath(day int) string {
	_, file, _, _ := runtime.Caller(0)
	return filepath.Join(filepath.Dir(file), "..", "..", "inputs", fmt.Sprintf("day%02d.txt", day))
}

// ReadInput reads the input for a day, or the file given as the first CLI arg.
func ReadInput(day int) string {
	path := InputPath(day)
	if len(os.Args) > 1 {
		path = os.Args[1]
	}
	b, err := os.ReadFile(path)
	if err != nil {
		panic(err)
	}
	return string(b)
}

var intRe = regexp.MustCompile(`-?\d+`)

// Ints extracts all integers from text.
func Ints(text string) []int {
	var out []int
	for _, m := range intRe.FindAllString(text, -1) {
		n, _ := strconv.Atoi(m)
		out = append(out, n)
	}
	return out
}
