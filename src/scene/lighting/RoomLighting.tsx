import { useFrame, useThree } from "@react-three/fiber";
import { useEffect, useRef } from "react";
import {
  BoxGeometry,
  Color,
  IcosahedronGeometry,
  MathUtils,
  Vector3,
  type DirectionalLight,
  type HemisphereLight,
  type PointLight,
} from "three";
import { mergeGeometries } from "three/addons/utils/BufferGeometryUtils.js";
import { lightBlend, presets, shadowBlockers } from "../../config/lighting.ts";
import { getObject } from "../../config/sceneObjects.ts";
import { timeAt, type Phase } from "../../config/timeOfDay.ts";
import { isTouch } from "../../lib/device.ts";
import { useTimeStore } from "../../state/useTimeStore.ts";
import { useViewStore } from "../../state/useViewStore.ts";
import { materials } from "../materials.ts";
import { ambientPaused, chairRotation, motion } from "../motion.ts";
import { AmbientOcclusion, NOT_SOLID } from "./AmbientOcclusion.tsx";
import { Glow } from "./Glow.tsx";
import { GroundShadow } from "./GroundShadow.tsx";

const touch = isTouch();
const shadowSize = touch ? 512 : 1024;
// Slow changes, like the drifting sun and swaying leaves, redraw shadows at this rate.
const shadowInterval = 1 / (touch ? 12 : 30);
const colors = Object.fromEntries(
  Object.entries(presets).map(([phase, { sun, fill }]) => [phase, [new Color(sun), new Color(fill)] as const]),
) as Record<Phase, readonly [Color, Color]>;
const target = new Vector3();
const sunPosition = new Vector3();
const [lanternX, lanternY, lanternZ] = getObject("lantern").position;
const [monitorX, monitorY, monitorZ] = getObject("monitor").position;
const blockers = shadowBlockers.map(({ position, size }) => {
  const box = new BoxGeometry(...size);
  const geometry = box.toNonIndexed().translate(...position);
  box.dispose();
  return geometry;
});
// Offstage leaves scatter sunlight over the paper, the front mats and the floor by the chair.
// The gap from z = -1.1 to -0.35 lets the window grid reach the desk.
for (const [y, z, count] of [
  [1.15, -1.45, 26], [1.7, -1.5, 26], [2.0, 0.1, 14], [1.0, 0.75, 30], [1.6, 0.95, 34], [1.25, 1.4, 34], [1.95, 1.5, 26],
] as const) {
  for (let i = 0; i < count; i++) {
    const angle = i * 2.39996;
    const spread = Math.sqrt((i + 0.5) / count);
    const leaf = new IcosahedronGeometry(0.026 + 0.009 * (i % 4), 0)
      .scale(0.5, 0.7, 1.35)
      .rotateX(angle * 1.7)
      .translate(-2.2 - 0.12 * Math.sin(angle * 3), y + 0.36 * spread * Math.sin(angle),
        z + 0.36 * spread * Math.cos(angle));
    blockers.push(leaf.index ? leaf.toNonIndexed() : leaf);
    if (leaf.index) leaf.dispose();
  }
}
const blockerGeometry = mergeGeometries(blockers);
for (const box of blockers) box.dispose();
if (!blockerGeometry) throw new Error("Unable to merge room shadow casters");

export function RoomLighting() {
  const sun = useRef<DirectionalLight>(null);
  const bounce = useRef<DirectionalLight>(null);
  const fill = useRef<HemisphereLight>(null);
  const lantern = useRef<PointLight>(null);
  const monitor = useRef<PointLight>(null);
  const shadow = useRef({ sun: new Vector3(), time: 0, chair: 0, book: 0 });
  const invalidate = useThree((state) => state.invalidate);

  // Rendering is on demand while a panel is open, so a new time must ask for a frame.
  useEffect(() => useTimeStore.subscribe(() => invalidate()), [invalidate]);

  useFrame(({ clock }, delta) => {
    if (!sun.current || !fill.current || !lantern.current || !monitor.current) return;
    const { from, to, progress: offset } = timeAt(useTimeStore.getState().position);
    const progress = MathUtils.smoothstep(offset, 0, 1);
    const a = presets[from];
    const b = presets[to];
    const { position, direct } = lightBlend(from, to, progress);
    const { view, section } = useViewStore.getState();
    const paused = ambientPaused();

    // A slowly moving light makes shadow edges flicker on a phone screen, so there the sun
    // rests at the nearer phase and glides over only when that changes.
    sunPosition.set(...a.position).lerp(target.set(...b.position), touch ? Math.round(position) : position);
    const direction = sun.current.position;
    const gliding = touch && !paused && view !== "loading" && direction.distanceTo(sunPosition) > 0.01;
    if (gliding) direction.lerp(sunPosition, 1 - Math.exp(-6 * Math.min(delta, 0.1)));
    else direction.copy(sunPosition);
    sun.current.color.copy(colors[from][0]).lerp(colors[to][0], position);
    sun.current.intensity = direct;

    const time = clock.elapsedTime;
    const last = shadow.current;
    const chair = chairRotation(section === "projects" ? motion.progress : 0);
    const book = section === "about" ? motion.progress : 0;
    const drifted = !paused || !last.sun.equals(direction);
    if (
      chair !== last.chair || book !== last.book || gliding ||
      (drifted && (view === "open" || time - last.time >= shadowInterval))
    ) {
      sun.current.shadow.needsUpdate = true;
      last.sun.copy(direction);
      last.time = time;
      last.chair = chair;
      last.book = book;
    }

    if (bounce.current) bounce.current.intensity = Math.min(direct * 0.15, 0.6);
    fill.current.color.copy(colors[from][1]).lerp(colors[to][1], progress);
    fill.current.intensity = MathUtils.lerp(a.ambient, b.ambient, progress);
    const flicker = paused ? 1 : 1 + 0.02 * (Math.sin(time * 11) + Math.sin(time * 17.3));
    lantern.current.intensity = MathUtils.lerp(a.lantern, b.lantern, progress) * flicker;
    monitor.current.intensity = MathUtils.lerp(a.monitor, b.monitor, progress);
    materials.M_lantern.emissiveIntensity = 0.55 + lantern.current.intensity / 4;
    materials.M_shoji_paper.emissive.copy(sun.current.color).lerp(colors.midday[1], 0.55);
    materials.M_shoji_paper.emissiveIntensity = 0.12 + direct * 0.23;
  }, -1);

  return (
    <>
      <hemisphereLight ref={fill} groundColor="#b3a393" />
      <directionalLight ref={bounce} position={[3, 4, 5]} color="#f6e9da" />
      <directionalLight
        ref={sun}
        castShadow
        shadow-autoUpdate={false}
        shadow-mapSize={[shadowSize, shadowSize]}
        shadow-camera-left={-3.2}
        shadow-camera-right={3.2}
        shadow-camera-top={3.2}
        shadow-camera-bottom={-3.2}
        shadow-camera-near={0.1}
        shadow-camera-far={16}
        shadow-radius={touch ? 2.1 : 4.2}
        shadow-intensity={0.86}
        shadow-normalBias={0.009}
        shadow-bias={-0.00025}
      />
      <pointLight ref={lantern} color="#ffc680" distance={2.5}
        position={[lanternX + 0.2, lanternY + 0.21, lanternZ + 0.12]} />
      <pointLight ref={monitor} color="#7fb0ff" distance={1.4}
        position={[monitorX, monitorY + 0.3, monitorZ + 0.3]} />
      <Glow
        position={[lanternX, lanternY + 0.2, lanternZ]}
        scale={[0.95, 0.95]}
        color="#ffb45e"
        update={(material) => {
          if (lantern.current) material.opacity = 0.16 + lantern.current.intensity * 0.075;
        }}
      />
      {/* Bloom on the paper beside the opening, then a faint haze in the doorway. */}
      {([[[-1.78, 1.3, -0.45], [1.3, 1.9], 0.03], [[-1.7, 1.1, 0.2], [1.5, 2.3], 0.02]] as const).map(
        ([position, scale, strength]) => (
          <Glow
            key={strength}
            position={[...position]}
            scale={[...scale]}
            color="#ffd9a0"
            update={(material) => {
              if (!sun.current) return;
              material.color.copy(sun.current.color);
              material.opacity = sun.current.intensity * strength;
            }}
          />
        ),
      )}
      <mesh geometry={blockerGeometry} castShadow layers={NOT_SOLID}>
        <meshBasicMaterial colorWrite={false} depthWrite={false} />
      </mesh>
      <GroundShadow />
      <AmbientOcclusion />
    </>
  );
}
