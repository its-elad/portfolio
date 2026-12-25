import { expect, test } from "vitest";
import { randomTwitch } from "./motion.ts";

test("a twitch rests, moves out and back, then waits again", () => {
  const twitch = randomTwitch(8, 20, 0.3, () => 0);
  expect(twitch(7.9)).toBe(0);
  expect(twitch(8.15)).toBeCloseTo(1);
  expect(twitch(8.4)).toBe(0);
  expect(twitch(16.55)).toBeCloseTo(1);
});

test("twitches missed during a pause don't play on return", () => {
  const twitch = randomTwitch(8, 20, 0.3, () => 0);
  expect(twitch(500)).toBe(0);
});
