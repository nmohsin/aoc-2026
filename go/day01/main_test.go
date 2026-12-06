package main

import "testing"

const example = `57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
`

func TestPart1(t *testing.T) {
	if got, want := Part1(example), 186276; got != want {
		t.Fatalf("Part1 = %d, want %d", got, want)
	}
}

func TestPart2(t *testing.T) {
	if got, want := Part2(example), 193050; got != want {
		t.Fatalf("Part2 = %d, want %d", got, want)
	}
}
