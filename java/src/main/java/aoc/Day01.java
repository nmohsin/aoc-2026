package aoc;

import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/** Day 01: Dusty Shed. */
public final class Day01 {
    private Day01() {}

    /** Distinct IDs ordered from most to least frequent (ties broken by ID). */
    private static List<Long> ranked(String text) {
        Map<Long, Integer> counts = new HashMap<>();
        for (long id : Aoc.ints(text)) {
            counts.merge(id, 1, Integer::sum);
        }
        return counts.keySet().stream()
                .sorted(Comparator.<Long, Integer>comparing(counts::get).reversed().thenComparing(id -> id))
                .toList();
    }

    private static long product(List<Long> ids) {
        return ids.stream().mapToLong(Long::longValue).reduce(1, (a, b) -> a * b);
    }

    public static long part1(String text) {
        return product(ranked(text).subList(0, 3));
    }

    public static long part2(String text) {
        List<Long> ids = ranked(text);
        return product(ids.subList(ids.size() - 3, ids.size()));
    }

    public static void main(String[] args) {
        String text = Aoc.readInput(1, args);
        System.out.println(part1(text));
        System.out.println(part2(text));
    }
}
