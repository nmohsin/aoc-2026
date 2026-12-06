package aoc;

import java.util.Arrays;

/** Day 00: smoke test - sum all integers in the input. */
public final class Day00 {
    public static long part1(String text) {
        return Arrays.stream(Aoc.ints(text)).sum();
    }

    public static void main(String[] args) {
        System.out.println(part1(Aoc.readInput(0, args)));
    }
}
