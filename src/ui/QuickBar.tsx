import type { FocusEvent } from "react";
import { phases, timeOfDay } from "../config/timeOfDay.ts";
import { noteLines } from "../content/note.ts";
import { profile } from "../content/profile.ts";
import { useTimeStore } from "../state/useTimeStore.ts";
import {
  targetSection,
  useViewStore,
  type Section,
} from "../state/useViewStore.ts";
import { Icon } from "./Icon.tsx";

const item =
  "flex min-h-11 cursor-pointer items-center justify-center gap-2 rounded-full px-4 transition-colors hover:bg-current/10 compact:px-3 max-[23rem]:px-1.5! max-[23rem]:text-sm";

function SectionButton({
  section,
  label,
}: {
  section: Section;
  label: string;
}) {
  const isCurrent = useViewStore((state) => targetSection(state) === section);
  const { openProjects, openAbout, openNote } = useViewStore.getState();
  const showFocus = ({ currentTarget }: FocusEvent) => {
    if (currentTarget.matches(":focus-visible"))
      useViewStore.setState({ focused: section });
  };
  return (
    <button
      type="button"
      id={`open-${section}`}
      aria-current={isCurrent || undefined}
      onClick={() => {
        if (section === "projects") openProjects();
        else if (section === "about") openAbout();
        else openNote();
      }}
      onFocus={showFocus}
      onBlur={() => useViewStore.setState({ focused: null })}
      className={`${item} relative after:absolute after:inset-x-4 after:bottom-1 after:h-[3px] after:rounded-full after:bg-gold after:opacity-0 aria-[current]:after:opacity-100`}
    >
      {label}
    </button>
  );
}

function TimeControl() {
  const { phase, position, auto, seek, toggleAuto } = useTimeStore();
  const { label } = timeOfDay[phase];

  return (
    <div className="flex items-center gap-2 px-2">
      <label className="flex min-h-11 items-center gap-2 text-sm">
        <span className="sr-only">Time of day</span>
        <span aria-hidden="true" className="w-14 text-center">{label}</span>
        <input
          type="range"
          min={0}
          max={phases.length}
          step={0.01}
          value={position}
          aria-valuetext={label}
          onChange={(event) => seek(event.currentTarget.valueAsNumber)}
          className="h-8 w-24 cursor-pointer accent-current"
        />
      </label>
      <button
        type="button"
        aria-label="Automatic time of day"
        aria-pressed={auto}
        onClick={toggleAuto}
        className="min-h-11 w-16 cursor-pointer rounded-full px-1 text-sm hover:bg-current/10"
      >
        {auto ? "Auto" : "Manual"}
      </button>
    </div>
  );
}

export function QuickBar() {
  const phase = useTimeStore((state) => state.phase);
  const { bar, barText } = timeOfDay[phase];
  const section = useViewStore(targetSection);
  const noteOpen = useViewStore(({ view, section }) => view === "open" && section === "note");
  const canReset = useViewStore(({ orbited }) => orbited) || section !== null;

  const reset = () => {
    useViewStore.getState().goHome();
    // This button is about to disappear, so focus needs a new home.
    document.getElementById(`open-${section ?? "about"}`)?.focus();
  };

  return (
    <nav
      aria-label="Quick access"
      style={{ backgroundColor: bar, color: barText }}
      className="absolute z-10 bottom-[calc(env(safe-area-inset-bottom)+0.75rem)] left-1/2 flex w-max max-w-[calc(100%-1.5rem)] -translate-x-1/2 flex-wrap items-center justify-center rounded-3xl p-1 font-medium shadow-lg shadow-black/10 backdrop-blur-md transition-colors duration-500 max-[34rem]:flex-col"
    >
      <div className="sr-only" role="status">{noteOpen ? `Note: ${noteLines.join(" ")}` : ""}</div>
      <div className="flex max-w-full touch-manipulation flex-wrap items-center justify-center">
        <SectionButton section="about" label="About" />
        <SectionButton section="projects" label="Projects" />
        <SectionButton section="note" label="Note" />
        {profile.resumePath && (
          <a
            href={import.meta.env.BASE_URL + profile.resumePath}
            target="_blank"
            rel="noreferrer"
            className={item}
          >
            Resume<span className="sr-only"> (PDF, opens in a new tab)</span>
          </a>
        )}
        {canReset && (
          <button
            type="button"
            aria-label="Reset view"
            onClick={reset}
            className={`${item} min-w-11`}
          >
            <Icon name="reset" />
            <span className="max-lg:hidden compact:hidden">Reset view</span>
          </button>
        )}
      </div>
      <span aria-hidden="true" className="mx-1 h-6 w-px bg-current/25 max-[34rem]:hidden" />
      <TimeControl />
    </nav>
  );
}
