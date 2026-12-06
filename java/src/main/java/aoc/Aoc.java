package aoc;

import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.regex.Pattern;

/** Shared helpers for Advent of Code solutions. */
public final class Aoc {
    private static final Pattern INT = Pattern.compile("-?\\d+");

    private Aoc() {}

    /** Reads args[0] if given, else inputs/dayNN.txt at the repo root (cwd = java/). */
    public static String readInput(int day, String[] args) {
        Path p = args.length > 0 ? Path.of(args[0]) : Path.of("..", "inputs", "day%02d.txt".formatted(day));
        try {
            return Files.readString(p);
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }

    public static long[] ints(String text) {
        return INT.matcher(text).results().mapToLong(m -> Long.parseLong(m.group())).toArray();
    }
}
