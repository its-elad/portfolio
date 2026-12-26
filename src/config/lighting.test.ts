import { expect, test } from "vitest";
import { lightBlend, presets } from "./lighting.ts";

test("daylight travels continuously without going dark between daytime phases", () => {
  expect(lightBlend("morning", "midday", 0.5)).toEqual({
    position: 0.5,
    direct: (presets.morning.direct + presets.midday.direct) / 2,
  });
});

test("the shared sun and moon light goes dark before changing position", () => {
  expect(lightBlend("evening", "night", 0.25)).toEqual({ position: 0, direct: presets.evening.direct / 2 });
  expect(lightBlend("evening", "night", 0.5)).toEqual({ position: 1, direct: 0 });
  expect(lightBlend("night", "morning", 1)).toEqual({ position: 1, direct: presets.morning.direct });
});
