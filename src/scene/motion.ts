import { Euler, MathUtils, Quaternion, Vector3 } from "three";
import { getObject } from "../config/sceneObjects.ts";
import { prefersReducedMotion } from "../lib/device.ts";
import { useViewStore, type Section } from "../state/useViewStore.ts";
import { openBook } from "./camera.ts";

const { lerp, smootherstep } = MathUtils;

/** Seconds from the room view to each section. */
export const durations: Record<Section, number> = { projects: 0.9, about: 1.6, note: 0.9 };

/**
 * How far the current section is open, from 0 to 1. The camera, chair and book
 * all follow this one value, so a movement can turn back at any moment.
 */
export const motion = { progress: 0 };

/** Idle motion rests under an open panel, and for people who ask for less of it. */
export const ambientPaused = () =>
  prefersReducedMotion() || useViewStore.getState().view === "open";

/** A quick out and back, at random moments `min` to `max` seconds apart. */
export function randomTwitch(min: number, max: number, length = 0.3, random = Math.random) {
  let start = min + random() * (max - min);
  return (time: number) => {
    if (time > start + length) start = time + min + random() * (max - min);
    return time < start ? 0 : Math.sin(Math.PI * (time - start) / length);
  };
}

const CHAIR_TIME = 0.7 / durations.projects;
const chairRest = getObject("chair").rotationY ?? 0;
const chairAside = Math.PI / 2; // backrest to the left, clear of the screen

export function chairRotation(progress: number) {
  return lerp(chairRest, chairAside, smootherstep(progress, 0, CHAIR_TIME));
}
const book = getObject("hero_book");
const [bookThickness, bookHeight, bookDepth] = book.size;
export const bookHalf = [bookDepth, bookHeight, bookThickness / 2] as const;

// The book moves by its spine, so it can open around it.
const onShelf = new Vector3(...book.position).add(
  new Vector3(0, bookHeight / 2, bookDepth / 2),
);
const pulledOut = onShelf.clone().setZ(-1.17);
const aboveMonitor = pulledOut.clone().setY(openBook.center.y);
const PULL_END = 0.35;

const spineOut = new Quaternion().setFromEuler(new Euler(0, Math.PI, 0));
const facingCamera = new Quaternion().setFromEuler(
  new Euler(-openBook.elevation, openBook.azimuth, 0, "YXZ"),
);

export function bookPose(progress: number) {
  const pull = smootherstep(progress, 0, PULL_END);
  const rise = smootherstep(progress, PULL_END * 0.8, 1);
  // Up first, then forward: this curve goes over the monitor.
  const position = onShelf
    .clone()
    .lerp(pulledOut, pull)
    .lerp(aboveMonitor, rise)
    .lerp(openBook.center, rise);
  const turn = smootherstep(progress, 0.45, 0.9);
  return {
    position,
    quaternion: spineOut.clone().slerp(facingCamera, turn),
    /** Angle of each half: a right angle is closed, 0 is flat open. */
    fold: lerp(Math.PI / 2, 0, smootherstep(progress, 0.6, 1)),
  };
}
