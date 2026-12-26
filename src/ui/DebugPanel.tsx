import { useFrame } from "@react-three/fiber";
import { useRef } from "react";
import { useSceneOptions } from "../config/sceneOptions.ts";
import { useViewStore } from "../state/useViewStore.ts";

const STATS_ID = "debug-stats";

/** Lives inside the canvas and writes to the panel without re-rendering it. */
export function DebugStats() {
  const sample = useRef({ frames: 0, time: 0 });
  useFrame(({ gl }, delta) => {
    const { current } = sample;
    current.frames++;
    current.time += delta;
    if (current.time < 0.5) return;
    const output = document.getElementById(STATS_ID);
    const { calls, triangles } = gl.info.render;
    if (output)
      output.textContent = `${Math.round(current.frames / current.time)} fps · ${calls} draw calls · ${triangles} triangles`;
    sample.current = { frames: 0, time: 0 };
  });
  return null;
}

/** Shown with `?debug` in the address. */
export function DebugPanel() {
  const { view, section } = useViewStore();
  const dockColor = useSceneOptions((options) => options.dockColor);
  const set = useSceneOptions.setState;

  return (
    <aside className="absolute top-2 left-2 flex flex-col gap-1 rounded bg-[#12161F]/85 p-3 text-sm text-[#E6EAF2]">
      <output id={STATS_ID}>…</output>
      <span>
        {view} {section}
      </span>
      <label>
        <input
          type="checkbox"
          checked={dockColor === "white"}
          onChange={(event) =>
            set({ dockColor: event.target.checked ? "white" : "black" })
          }
        />{" "}
        White dock
      </label>
    </aside>
  );
}
