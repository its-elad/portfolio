export const phases = ["morning", "midday", "evening", "night"] as const;
export type Phase = (typeof phases)[number];
export const phaseSeconds = 50;

export function timeAt(position: number) {
  const index = Math.floor(position);
  return {
    from: phases[index % phases.length]!,
    to: phases[(index + 1) % phases.length]!,
    progress: position - index,
  };
}

interface PhaseColors {
  label: string;
  background: string;
  bar: string;
  barText: string;
  /** Book paper. Stays light enough for ink text in every phase. */
  paper: string;
}

// prettier-ignore
export const timeOfDay: Record<Phase, PhaseColors> = {
  morning: { label: "Morning", background: "#AAA198", bar: "#FFF6E6D9", barText: "#2E2620", paper: "#F6EFE0" },
  midday: { label: "Midday", background: "#B7AEA4", bar: "#FCFCFAD9", barText: "#2E2620", paper: "#F9F4E9" },
  evening: { label: "Evening", background: "#B98F74", bar: "#F6CD98E6", barText: "#2E2620", paper: "#F3E3CA" },
  night: { label: "Night", background: "#1B2136", bar: "#2A3354E6", barText: "#E6EAF2", paper: "#E2D9C8" },
};
