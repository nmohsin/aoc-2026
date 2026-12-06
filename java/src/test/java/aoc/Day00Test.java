package aoc;

import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Test;

class Day00Test {
    private static final String EXAMPLE = """
            1
            2
            -3
            10
            """;

    @Test
    void part1() {
        assertEquals(10, Day00.part1(EXAMPLE));
    }
}
