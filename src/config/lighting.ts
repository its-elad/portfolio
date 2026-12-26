import type { Phase } from "./timeOfDay.ts";

type Vec3 = [number, number, number];

interface LightPreset {
  position: Vec3;
  sun: string;
  direct: number;
  fill: string;
  ambient: number;
  lantern: number;
  /** Blue screen light on the desk. */
  monitor: number;
}

// prettier-ignore
export const presets: Record<Phase, LightPreset> = {
  morning: { position: [-5, 3.65, -0.35], sun: "#ffe6c4", direct: 8.5, fill: "#eeeaf0", ambient: 1.2, lantern: 1.5, monitor: 0.1 },
  midday: { position: [-5, 8, 0], sun: "#fff4e0", direct: 4.3, fill: "#fbf9f4", ambient: 2.3, lantern: 0.35, monitor: 0.08 },
  evening: { position: [-5, 2.2, 1.15], sun: "#ffb472", direct: 4, fill: "#f6d6c0", ambient: 1.75, lantern: 1.7, monitor: 0.3 },
  night: { position: [-5, 4.5, -0.7], sun: "#a5bcff", direct: 0.9, fill: "#9aaee6", ambient: 1.05, lantern: 3.6, monitor: 0.7 },
};

export const shadowBlockers: { size: Vec3; position: Vec3 }[] = [
  { size: [3.6, 0.04, 3.6], position: [0, 2.52, 0] },
  { size: [3.6, 2.5, 0.04], position: [0, 1.25, 1.82] },
  { size: [0.04, 2.5, 3.6], position: [1.82, 1.25, 0] },
];

export function lightBlend(from: Phase, to: Phase, progress: number) {
  const changesSource = (from === "night") !== (to === "night");
  return {
    position: changesSource ? Number(progress >= 0.5) : progress,
    direct: changesSource
      ? progress < 0.5
        ? presets[from].direct * (1 - 2 * progress)
        : presets[to].direct * (2 * progress - 1)
      : presets[from].direct + (presets[to].direct - presets[from].direct) * progress,
  };
}
