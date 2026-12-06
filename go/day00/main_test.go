package main

import "testing"

const example = `1
2
-3
10
`

func TestPart1(t *testing.T) {
	if got := Part1(example); got != 10 {
		t.Fatalf("Part1 = %d, want 10", got)
	}
}
