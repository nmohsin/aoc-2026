// Day 00: smoke test - sum all integers in the input.
package main

import (
	"fmt"

	"aoc2026/aoc"
)

func Part1(text string) int {
	sum := 0
	for _, n := range aoc.Ints(text) {
		sum += n
	}
	return sum
}

func main() {
	fmt.Println(Part1(aoc.ReadInput(0)))
}
