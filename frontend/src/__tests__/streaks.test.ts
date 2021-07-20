import { computeCompletionPercent, formatDuration, formatStreakLabel } from "../utils/streaks";

test("formatDuration renders minutes and hours", () => {
  expect(formatDuration(45)).toBe("45 min");
  expect(formatDuration(90)).toBe("1h 30m");
  expect(formatDuration(120)).toBe("2h");
});

test("computeCompletionPercent handles empty and overflow counts", () => {
  expect(computeCompletionPercent(0, 0)).toBe(0);
  expect(computeCompletionPercent(3, 4)).toBe(75);
  expect(computeCompletionPercent(5, 4)).toBe(100);
});

test("formatStreakLabel pluralizes days", () => {
  expect(formatStreakLabel(0)).toBe("No active streak");
  expect(formatStreakLabel(1)).toBe("1 day streak");
  expect(formatStreakLabel(7)).toBe("7 days streak");
});
