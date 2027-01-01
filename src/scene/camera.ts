import { MathUtils, Vector3, type PerspectiveCamera } from "three";
import { getObject } from "../config/sceneObjects.ts";
import type { Section } from "../state/useViewStore.ts";

const { clamp, degToRad, lerp } = MathUtils;

export const FOV = 25;

/** Angles in radians. Azimuth 0 looks toward -z, straight at the shelf wall. */
interface Angles {
  azimuth: number;
  elevation: number;
}

export interface Pose extends Angles {
  target: Vector3;
  distance: number;
}

/** The surface the camera faces squarely. */
interface Surface extends Angles {
  center: Vector3;
  width: number;
  height: number;
  /** Share of the window it covers, in the direction that fills up first. */
  fill: number;
}

export const roomAngles: Angles = {
  azimuth: degToRad(45),
  elevation: degToRad(33),
};

export const orbitLimits = {
  azimuth: [degToRad(25), degToRad(65)],
  elevation: [degToRad(20), degToRad(50)],
} as const;

const ROOM_FILL = 0.92;const roomTarget = new Vector3(0, 0.9, 0);
const roomCorners = [-1.9, 1.8].flatMap((x) =>
  [-0.2, 2.5].flatMap((y) => [-1.9, 1.8].map((z) => new Vector3(x, y, z))),
);

function axes({ azimuth, elevation }: Angles) {
  const right = new Vector3(Math.cos(azimuth), 0, -Math.sin(azimuth));
  const toCamera = new Vector3(
    Math.sin(azimuth) * Math.cos(elevation),
    Math.sin(elevation),
    Math.cos(azimuth) * Math.cos(elevation),
  );
  return { right, toCamera, up: toCamera.clone().cross(right) };
}

/** The closest distance at which every point fits inside the window. */
function fitDistance(
  points: Vector3[],
  target: Vector3,
  angles: Angles,
  aspect: number,
  fill: number,
  verticalFill = fill,
) {
  const { right, up, toCamera } = axes(angles);
  const tangent = Math.tan(degToRad(FOV) / 2);
  const tanY = tangent * verticalFill;
  const tanX = tangent * aspect * fill;
  return Math.max(
    ...points.map((point) => {
      const offset = point.clone().sub(target);
      return (
        offset.dot(toCamera) +
        Math.max(
          Math.abs(offset.dot(right)) / tanX,
          Math.abs(offset.dot(up)) / tanY,
        )
      );
    }),
  );
}

export function roomPose(angles: Angles, aspect: number): Pose {
  return {
    ...angles,
    target: roomTarget,
    distance: fitDistance(roomCorners, roomTarget, angles, aspect, ROOM_FILL),
  };
}

const monitor = getObject("monitor");
// Match the glass vertices in blender/props/monitor.py.
const glassDepth = (x: number) => 0.072 + 0.04 * (x / 0.625) ** 2;
const screen: Surface = {
  center: new Vector3(...monitor.position).add(new Vector3(0, 0.35, glassDepth(0))),
  width: 1.2,
  height: 0.49,
  azimuth: 0,
  elevation: 0,
  fill: 0.9,
};

export const openBook: Surface = {
  center: new Vector3(0.1, 1.85, -0.7),
  width: 0.36,
  height: 0.26,
  azimuth: degToRad(30),
  elevation: degToRad(15),
  fill: 0.85,
};

// The page faces sit just behind the hinge plane in the fully open GLB.
const bookPaper: Surface = {
  ...openBook,
  width: 0.358,
  height: 0.258,
  center: openBook.center.clone().addScaledVector(axes(openBook).toCamera, -0.0013),
};

const note = getObject("sticky_note");
const noteSurface: Surface = {
  center: new Vector3(...note.position).add(new Vector3(0, note.size[1], 0)),
  width: note.size[0],
  height: note.size[2],
  azimuth: note.rotationY ?? 0,
  elevation: degToRad(89.9),
  fill: 0.8,
};

/** Portrait windows show only the right page of the book. */
function getSurface(section: Section, aspect: number): Surface {
  if (section === "projects") return screen;
  if (section === "note") return noteSurface;
  if (aspect > 1) return bookPaper;
  const width = bookPaper.width / 2;
  const center = bookPaper.center
    .clone()
    .addScaledVector(axes(bookPaper).right, width / 2);
  return { ...bookPaper, center, width, fill: 0.9 };
}

export function surfaceOutline(section: Section, aspect: number) {
  if (section === "projects") {
    const edge = (height: number, direction: number) =>
      Array.from({ length: 17 }, (_, i) => {
        const x = direction * screen.width * (i / 16 - 0.5);
        return screen.center.clone().add(new Vector3(x, height, glassDepth(x) - glassDepth(0)));
      });
    return [...edge(screen.height / 2, 1), ...edge(-screen.height / 2, -1)];
  }
  const surface = getSurface(section, aspect);
  const { right, up } = axes(surface);
  return ([[-0.5, 0.5], [0.5, 0.5], [0.5, -0.5], [-0.5, -0.5]] as const).map(([x, y]) =>
    surface.center.clone()
      .addScaledVector(right, x * surface.width)
      .addScaledVector(up, y * surface.height),
  );
}

export function sectionPose(section: Section, aspect: number, verticalLimit = 1): Pose {
  const surface = getSurface(section, aspect);
  const { center, azimuth, elevation, fill } = surface;
  return {
    target: center,
    azimuth,
    elevation,
    distance: fitDistance(surfaceOutline(section, aspect), center, surface, aspect, fill, Math.min(fill, verticalLimit)),
  };
}

export function projectPanel(section: Section, camera: PerspectiveCamera, width: number, height: number) {
  const outline = surfaceOutline(section, width / height).map((point) => {
    const { x, y } = point.project(camera);
    return { x: (1 + x) * width / 2, y: (1 - y) * height / 2 };
  });
  const left = Math.min(...outline.map(({ x }) => x));
  const top = Math.min(...outline.map(({ y }) => y));
  const panelWidth = Math.max(...outline.map(({ x }) => x)) - left;
  const panelHeight = Math.max(...outline.map(({ y }) => y)) - top;
  const clip = section === "projects" ? `polygon(${outline.map(({ x, y }) =>
    `${((x - left) / panelWidth * 100).toFixed(4)}% ${((y - top) / panelHeight * 100).toFixed(4)}%`,
  ).join(", ")})` : "";
  const curve = section === "projects" ? Math.max(...outline.slice(0, 17).map(({ y }) => y)) - top : 0;
  return { left, top, width: panelWidth, height: panelHeight, curve, clip };
}

export function blendPoses(from: Pose, to: Pose, amount: number): Pose {
  return {
    target: from.target.clone().lerp(to.target, amount),
    azimuth: lerp(from.azimuth, to.azimuth, amount),
    elevation: lerp(from.elevation, to.elevation, amount),
    distance: lerp(from.distance, to.distance, amount),
  };
}

export const MAX_ZOOM = 3;

/** A magnified window onto the fitted room. `x` and `y` are its corner, as shares of the canvas. */
export interface Zoom {
  scale: number;
  x: number;
  y: number;
}

export const noZoom: Zoom = { scale: 1, x: 0, y: 0 };

/**
 * Magnifies by `factor`, taking what is under `from` to `to` (shares of the canvas).
 * The window stays inside the fitted view, so zooming all the way out recenters the room.
 */
export function zoomAbout(
  { scale, x, y }: Zoom,
  factor: number,
  from: { x: number; y: number },
  to = from,
): Zoom {
  const next = clamp(scale * factor, 1, MAX_ZOOM);
  const edge = 1 - 1 / next;
  return {
    scale: next,
    x: clamp(x + from.x / scale - to.x / next, 0, edge),
    y: clamp(y + from.y / scale - to.y / next, 0, edge),
  };
}

export function applyZoom(camera: PerspectiveCamera, { scale, x, y }: Zoom, width: number, height: number) {
  if (scale > 1) camera.setViewOffset(width, height, x * width, y * height, width / scale, height / scale);
  else if (camera.view?.enabled) camera.clearViewOffset();
}

export function applyPose(camera: PerspectiveCamera, pose: Pose) {
  camera.position
    .copy(pose.target)
    .addScaledVector(axes(pose).toCamera, pose.distance);
  camera.lookAt(pose.target);
  // Depth precision falls with distance over `near`. A fixed small value makes the floor's
  // shadow layers flicker on phones, where the camera stands twice as far back.
  camera.near = pose.distance / 10;
  camera.updateProjectionMatrix();
}
