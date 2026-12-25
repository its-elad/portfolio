import { create } from "zustand";
import { phases, phaseSeconds, timeAt, type Phase } from "../config/timeOfDay.ts";
import { prefersReducedMotion } from "../lib/device.ts";

interface TimeStore {
  phase: Phase;
  position: number;
  auto: boolean;
  toggleAuto: () => void;
  seek: (position: number) => void;
  advance: (elapsedSeconds: number) => void;
}

export const useTimeStore = create<TimeStore>((set) => ({
  phase: "morning",
  position: 0,
  auto: !prefersReducedMotion(),
  toggleAuto: () => set(({ auto }) => ({ auto: !auto })),
  seek: (position) => set({ position, phase: timeAt(position).from }),
  advance: (elapsedSeconds) => set((state) => {
    if (!state.auto) return state;
    const position = (state.position + elapsedSeconds / phaseSeconds) % phases.length;
    return { position, phase: timeAt(position).from };
  }),
}));
