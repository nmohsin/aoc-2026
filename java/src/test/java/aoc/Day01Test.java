package aoc;

import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Test;

class Day01Test {
    private static final String EXAMPLE = """
            57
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
            """;

    @Test
    void part1() {
        assertEquals(186276, Day01.part1(EXAMPLE));
    }

    @Test
    void part2() {
        assertEquals(193050, Day01.part2(EXAMPLE));
    }
}
