import { useEffect } from "react";
import { noteLines } from "../content/note.ts";
import { useViewStore } from "../state/useViewStore.ts";

/** Takes the room's place when 3D isn't available. */
export function SimpleVersion() {
  const { view, section, arrived, goHome } = useViewStore();

  // There is no camera to wait for, so every movement ends at once.
  useEffect(() => {
    if (view !== "room" && view !== "open") arrived();
  }, [view, arrived]);

  return (
    <div
      className="absolute inset-0 grid place-items-center p-6 text-center"
      onClick={goHome}
    >
      <p className="max-w-sm rounded-xl bg-paper p-6 text-ink">
        {view === "open" && section === "note"
          ? noteLines.map((line, index) => <span className="block" key={index}>{line}</span>)
          : "The 3D room isn’t available here. Everything else is in the bar."}
      </p>
    </div>
  );
}
