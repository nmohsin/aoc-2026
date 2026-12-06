// Day 01: Dusty Shed.
package main

import (
	"fmt"
	"slices"

	"aoc2026/aoc"
)

// ranked returns the distinct IDs ordered from most to least frequent
// (ties broken by ID so the result is deterministic).
func ranked(text string) []int {
	counts := map[int]int{}
	for _, id := range aoc.Ints(text) {
		counts[id]++
	}
	ids := make([]int, 0, len(counts))
	for id := range counts {
		ids = append(ids, id)
	}
	slices.SortFunc(ids, func(a, b int) int {
		if counts[a] != counts[b] {
			return counts[b] - counts[a]
		}
		return a - b
	})
	return ids
}

func product(ids []int) int {
	p := 1
	for _, id := range ids {
		p *= id
	}
	return p
}

func Part1(text string) int {
	return product(ranked(text)[:3])
}

func Part2(text string) int {
	ids := ranked(text)
	return product(ids[len(ids)-3:])
}

func main() {
	text := aoc.ReadInput(1)
	fmt.Println(Part1(text))
	fmt.Println(Part2(text))
}
