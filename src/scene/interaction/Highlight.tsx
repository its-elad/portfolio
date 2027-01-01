import { useRef } from "react";
import { MathUtils } from "three";
import { sceneObjects } from "../../config/sceneObjects.ts";
import { useViewStore, type Section } from "../../state/useViewStore.ts";
import { Glow } from "../lighting/Glow.tsx";

const PULSE = 0.8; // seconds

/** A soft glow on what can be clicked: twice on arrival, then on hover and focus. */
function Highlight({ action, ...glow }: {
  action: Section;
  position: [number, number, number];
  scale: [number, number];
}) {
  const state = useRef({ level: 0, arrived: undefined as number | undefined });
  return (
    <Glow
      {...glow}
      color="#ffd37a"
      update={(material, delta, time) => {
        const { view, hovered, focused } = useViewStore.getState();
        const inRoom = view === "room";
        const current = state.current;
        if (inRoom) current.arrived ??= time;
        const age = time - (current.arrived ?? time);
        const pulse = age < PULSE * 2 ? 0.5 - 0.5 * Math.cos((age / PULSE) * Math.PI * 2) : 0;
        const active = (hovered ?? focused) === action;
        current.level = MathUtils.damp(current.level, inRoom && active ? 1 : 0, 20, delta);
        material.opacity = 0.45 * Math.max(current.level, inRoom ? pulse : 0);
      }}
    />
  );
}

export function Highlights() {
  return sceneObjects.map(({ id, action, size: [width, height, depth], position: [x, y, z] }) =>
    action && action !== "note" && (
      <Highlight
        key={id}
        action={action}
        position={[x, y + height / 2, z + depth / 2]}
        scale={[Math.max(width * 1.5, 0.45), height * 1.7]}
      />
    ),
  );
}
