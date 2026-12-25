import { expect, test } from "vitest";
import { timeAt } from "../config/timeOfDay.ts";
import { useTimeStore } from "./useTimeStore.ts";

test("manual mode holds the current time and auto resumes from a scrubbed position", () => {
  useTimeStore.setState({ auto: true });
  const { seek, toggleAuto, advance } = useTimeStore.getState();
  seek(0);
  advance(25);
  toggleAuto();
  advance(50);
  expect(useTimeStore.getState().position).toBe(0.5);
  seek(2.75);
  expect(useTimeStore.getState()).toMatchObject({ phase: "evening", auto: false });
  toggleAuto();
  advance(25);
  expect(useTimeStore.getState()).toMatchObject({ phase: "night", position: 3.25 });
  advance(50);
  expect(useTimeStore.getState()).toMatchObject({ phase: "morning", position: 0.25 });
});

test("the slider covers the last transition and ends at next morning", () => {
  expect(timeAt(3.5)).toEqual({ from: "night", to: "morning", progress: 0.5 });
  expect(timeAt(4)).toEqual({ from: "morning", to: "midday", progress: 0 });
});
