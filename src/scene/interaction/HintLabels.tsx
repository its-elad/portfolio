import { Html } from "@react-three/drei";
import { useEffect, useState } from "react";
import { sceneObjects } from "../../config/sceneObjects.ts";
import { isTouch } from "../../lib/device.ts";
import { useViewStore } from "../../state/useViewStore.ts";

const INTRO = 4000; // ms
const names = { projects: "Projects", about: "About Me", note: "Note" };

/** Names the clickable objects: on hover and focus, and at first on touch. */
export function HintLabels() {
  const isRoom = useViewStore(({ view }) => view === "room");
  const active = useViewStore(({ hovered, focused }) => hovered ?? focused);
  const [isIntro, setIsIntro] = useState(isTouch);

  useEffect(() => {
    if (!isRoom || !isIntro) return;
    const timer = setTimeout(() => setIsIntro(false), INTRO);
    return () => clearTimeout(timer);
  }, [isRoom, isIntro]);

  return sceneObjects.map(({ id, action, size, position: [x, y, z] }) => {
    if (!action) return null;
    const isShown = isRoom && (isIntro || active === action);
    return (
      <Html
        key={id}
        center
        position={[x, y + size[1] + 0.12, z]}
        zIndexRange={[0, 0]}
        style={{ pointerEvents: "none" }}
      >
        <span
          aria-hidden="true"
          className={`rounded-full bg-ink px-3 py-1 text-sm whitespace-nowrap text-paper transition-opacity duration-150 ${isShown ? "" : "opacity-0"}`}
        >
          {names[action]}
        </span>
      </Html>
    );
  });
}
