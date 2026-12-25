import { useProgress } from "@react-three/drei";
import { useState } from "react";
import { useViewStore } from "../state/useViewStore.ts";

const door =
  "shoji absolute inset-y-0 w-1/2 transition-transform duration-[800ms] ease-in-out motion-reduce:transition-none";

export function LoadingScreen() {
  const isLoading = useViewStore(({ view }) => view === "loading");
  const progress = useProgress((state) => state.progress);
  // Files are discovered while loading, so the raw value can go backward.
  const [highest, setHighest] = useState(0);
  if (progress > highest) setHighest(progress);
  const shown = isLoading ? Math.round(highest) : 100;

  return (
    <div
      className={`absolute inset-0 z-10 overflow-hidden transition-[visibility,opacity] duration-[800ms] ${isLoading ? "" : "pointer-events-none invisible motion-reduce:opacity-0"}`}
    >
      <div
        className={`${door} left-0 ${isLoading ? "" : "motion-safe:-translate-x-full"}`}
      />
      <div
        className={`${door} right-0 ${isLoading ? "" : "motion-safe:translate-x-full"}`}
      />
      <div
        role="progressbar"
        aria-label="Loading the room"
        aria-valuenow={shown}
        className={`absolute inset-0 m-auto flex h-52 w-40 flex-col items-center justify-center gap-3 rounded-xl bg-paper text-ink transition-opacity duration-200 ${isLoading ? "" : "opacity-0"}`}
      >
        <div className="flex flex-col items-center" aria-hidden="true">
          <span className="h-2 w-10 rounded-t bg-ink" />
          <span className="relative h-24 w-20 overflow-hidden rounded-2xl border-2 border-ink bg-[#E5D9C3]">
            <span
              className="absolute inset-0 origin-bottom bg-linear-to-t from-gold to-[#FFE3A3] transition-transform duration-300"
              style={{ transform: `scaleY(${shown / 100})` }}
            />
            <span className="absolute inset-0 bg-[repeating-linear-gradient(transparent_0_13px,#2E262040_13px_15px)]" />
          </span>
          <span className="h-2 w-10 rounded-b bg-ink" />
        </div>
        <span className="tabular-nums">{shown}%</span>
      </div>
    </div>
  );
}
