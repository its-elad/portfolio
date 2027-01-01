import { Box3, Euler, Matrix4, PerspectiveCamera, Ray, Vector3 } from "three";
import { describe, expect, test } from "vitest";
import {
  getObject,
  sceneObjects,
  type SceneObject,
} from "../config/sceneObjects.ts";
import {
  applyPose,
  FOV,
  orbitLimits,
  projectPanel,
  roomAngles,
  roomPose,
  sectionPose,
  surfaceOutline,
  zoomAbout,
  MAX_ZOOM,
  noZoom,
} from "./camera.ts";
import { bookHalf, bookPose, chairRotation } from "./motion.ts";

type Boxed = Pick<SceneObject, "size" | "position" | "rotationY">;

const shelfParts: Boxed[] = [
  { size: [3.45, 0.75, 0.45], position: [0, 0, 0] },
  { size: [3.45, 0.03, 0.36], position: [0, 1.37, -0.045] },
  { size: [3.45, 0.03, 0.30], position: [0, 1.89, -0.075] },
  ...[-0.87, 0.39].map((x): Boxed => ({
    size: [0.03, 0.49, 0.30], position: [x, 1.4, -0.075],
  })),
];

const chairParts: Boxed[] = [
  { size: [0.62, 0.10, 0.075], position: [0, 0, 0] },
  { size: [0.075, 0.10, 0.62], position: [0, 0, 0] },
  { size: [0.094, 0.40, 0.094], position: [0, 0.04, 0] },
  { size: [0.51, 0.125, 0.50], position: [0, 0.42, 0.022] },
  { size: [0.48, 0.61, 0.099], position: [0, 0.45, -0.257] },
  { size: [0.32, 0.133, 0.106], position: [0, 1.017, -0.25] },
  ...[-0.279, 0.279].flatMap((x): Boxed[] => [
    { size: [0.037, 0.18, 0.045], position: [x, 0.49, -0.004] },
    { size: [0.062, 0.045, 0.31], position: [x, 0.645, 0.025] },
  ]),
];

function bounds({ size, position, rotationY = 0 }: Boxed) {
  const [width, height, depth] = size;
  return new Box3(
    new Vector3(-width / 2, 0, -depth / 2),
    new Vector3(width / 2, height, depth / 2),
  ).applyMatrix4(
    new Matrix4()
      .makeRotationFromEuler(new Euler(0, rotationY, 0))
      .setPosition(...position),
  );
}

// Touching is fine, so shrink each box by a hair.
const overlaps = (a: Box3, b: Box3) =>
  a.clone().expandByScalar(-0.001).intersectsBox(b);

function chairBounds(step: number) {
  return bounds({ ...getObject("chair"), rotationY: chairRotation(step) });
}

const steps = Array.from({ length: 101 }, (_, index) => index / 100);
const outside = ["room_shell", "shoji_fixed", "branch"];

test("zoom keeps the pointed spot in place and recenters when zoomed out", () => {
  const spot = { x: 0.8, y: 0.3 };
  const near = zoomAbout(noZoom, 2, spot);
  expect(near.x + spot.x / near.scale).toBeCloseTo(spot.x);
  expect(near.y + spot.y / near.scale).toBeCloseTo(spot.y);
  expect(zoomAbout(near, 10, spot).scale).toBe(MAX_ZOOM);
  expect(zoomAbout(near, 0.1, { x: 0, y: 1 })).toEqual(noZoom);
  // Sliding two fingers never shows past the edge of the room view.
  expect(zoomAbout(near, 1, spot, { x: -5, y: 5 })).toEqual({ scale: 2, x: 0.5, y: 0 });
});

test("the sliding shoji shares the fixed panels' sill and head heights", () => {
  const fixed = bounds(getObject("shoji_fixed"));
  const sliding = bounds(getObject("shoji_door"));
  expect(sliding.min.y).toBeCloseTo(fixed.min.y);
  expect(sliding.max.y).toBeCloseTo(fixed.max.y);
});

test("the 3DS fits inside the raised tray rim and sits on its floor", () => {
  const tray = getObject("tray_3ds");
  const handheld = getObject("new_3ds");
  expect(handheld.position[1]).toBeCloseTo(tray.position[1] + 0.04);
  expect(handheld.size[0]).toBeLessThan(tray.size[0] - 0.032);
  expect(handheld.size[2]).toBeLessThan(tray.size[2] - 0.032);
});

describe("layout", () => {
  const props = sceneObjects.filter(
    ({ id }) => ![...outside, "shelving", "desk"].includes(id),
  );
  const desk = getObject("desk");
  const shelfPosition = new Vector3(...getObject("shelving").position);
  const furniture = [
    ...shelfParts.map((part) => bounds(part).translate(shelfPosition)),
    bounds(desk),
  ];

  test("nothing overlaps", () => {
    const clashes = props.flatMap((a, index) => [
      ...props
        .slice(index + 1)
        .filter((b) => !(a.id === "tray_3ds" && b.id === "new_3ds") && overlaps(bounds(a), bounds(b)))
        .map((b) => `${a.id} and ${b.id}`),
      ...furniture
        .filter((block) => overlaps(bounds(a), block))
        .map(() => `${a.id} and furniture`),
    ]);
    expect(clashes).toEqual([]);
  });

  test("everything is inside the room", () => {
    const room = new Box3(
      new Vector3(-1.82, 0, -1.8),
      new Vector3(1.8, 2.5, 1.8),
    ).expandByScalar(0.001);
    const strays = props.filter((prop) => !room.containsBox(bounds(prop)));
    expect(strays.map(({ id }) => id)).toEqual([]);
  });

  test("the chair swivels without touching anything", () => {
    const obstacles = [
      ...furniture,
      ...props.filter(({ id }) => id !== "chair").map(bounds),
    ];
    for (const step of steps) {
      const chair = chairBounds(step);
      expect(obstacles.some((obstacle) => overlaps(chair, obstacle))).toBe(
        false,
      );
    }
  });

  test("the book leaves the shelf without touching anything", () => {
    const obstacles = [
      ...furniture,
      ...props.filter(({ id }) => id !== "hero_book").map(bounds),
    ];
    const [width, height, thickness] = bookHalf;
    const grid = [0, 0.25, 0.5, 0.75, 1];
    for (const step of steps) {
      const { position, quaternion, fold } = bookPose(step);
      for (const side of [-1, 1]) {
        const points = grid.flatMap((u) =>
          grid.flatMap((v) =>
            [0, -thickness].map((z) =>
              new Vector3(side * u * width, (v - 0.5) * height, z)
                .applyEuler(new Euler(0, -side * fold, 0))
                .applyQuaternion(quaternion)
                .add(position),
            ),
          ),
        );
        // The closed book fills its slot on the shelf exactly.
        const hit = obstacles.some((obstacle) => {
          const inner = obstacle.clone().expandByScalar(-0.001);
          return points.some((point) => inner.containsPoint(point));
        });
        expect(hit, `at ${step}`).toBe(false);
      }
    }
  });
});

describe.each([
  ["portrait phone", 390 / 844],
  ["square", 1],
  ["laptop", 16 / 9],
  ["ultrawide", 21 / 9],
])("camera on a %s", (_, aspect) => {
  const camera = new PerspectiveCamera(FOV, aspect, 0.1, 60);
  const project = (point: Vector3) => {
    camera.updateMatrixWorld();
    camera.updateProjectionMatrix();
    const { x, y } = point.clone().project(camera);
    return Math.max(Math.abs(x), Math.abs(y));
  };

  test("the whole room fits from every angle", () => {
    const room = new Box3(
      new Vector3(-1.9, -0.2, -1.9),
      new Vector3(1.8, 2.5, 1.8),
    );
    for (const azimuth of [...orbitLimits.azimuth, roomAngles.azimuth])
      for (const elevation of [
        ...orbitLimits.elevation,
        roomAngles.elevation,
      ]) {
        applyPose(camera, roomPose({ azimuth, elevation }, aspect));
        const corners = [room.min.x, room.max.x].flatMap((x) =>
          [room.min.y, room.max.y].flatMap((y) =>
            [room.min.z, room.max.z].map((z) => new Vector3(x, y, z)),
          ),
        );
        expect(Math.max(...corners.map(project))).toBeCloseTo(0.92);
      }
  });

  test("the swiveled chair is out of the way of the screen", () => {
    applyPose(camera, sectionPose("projects", aspect));
    const chair = new Matrix4()
      .makeRotationY(chairRotation(1))
      .setPosition(...getObject("chair").position)
      .invert();
    const parts = chairParts.map(bounds);
    for (const corner of surfaceOutline("projects", aspect)) {
      const direction = corner.sub(camera.position).normalize();
      const ray = new Ray(camera.position.clone(), direction).applyMatrix4(chair);
      expect(parts.some((part) => ray.intersectsBox(part))).toBe(false);
    }
  });

  test("the note fits above the quick bar", () => {
    applyPose(camera, sectionPose("note", aspect, 0.65));
    for (const point of surfaceOutline("note", aspect)) {
      project(point);
      expect(Math.abs(point.clone().project(camera).y)).toBeLessThanOrEqual(0.650001);
      expect(project(point)).toBeLessThanOrEqual(0.800001);
    }
  });

  test("the camera aligns with the rotated note", () => {
    const note = getObject("sticky_note");
    const rotation = note.rotationY ?? 0;
    expect(sectionPose("note", aspect).azimuth).toBeCloseTo(rotation);
    applyPose(camera, sectionPose("note", aspect));
    camera.updateMatrixWorld();
    const corner = (x: number, z: number) =>
      new Vector3(x * note.size[0] / 2, note.size[1], z * note.size[2] / 2)
        .applyAxisAngle(new Vector3(0, 1, 0), rotation)
        .add(new Vector3(...note.position))
        .project(camera);
    const topLeft = corner(-1, -1);
    const topRight = corner(1, -1);
    const bottomLeft = corner(-1, 1);
    expect(topLeft.y).toBeCloseTo(topRight.y, 3);
    expect(topLeft.x).toBeCloseTo(bottomLeft.x, 3);
  });

  test.each(["projects", "about"] as const)("%s fits and projects to its exact overlay bounds", (section) => {
    applyPose(camera, sectionPose(section, aspect));
    const points = surfaceOutline(section, aspect);
    const fill = section === "projects" || aspect <= 1 ? 0.9 : 0.85;
    expect(Math.max(...points.map(project))).toBeCloseTo(fill);
    for (const height of [240, 900, 1440]) {
      const width = height * aspect;
      const rect = projectPanel(section, camera, width, height);
      expect(rect.left + rect.width / 2).toBeCloseTo(width / 2);
      expect(rect.top + rect.height / 2).toBeCloseTo(height / 2);
      if (section === "about") {
        expect(rect.width / rect.height).toBeCloseTo((aspect <= 1 ? 0.179 : 0.358) / 0.258);
        expect(rect.clip).toBe("");
      } else {
        expect(rect.clip).toMatch(/^polygon\(0\.0000% 0\.0000%/);
        // The center of the curved glass projects lower than either top corner.
        expect(rect.curve).toBeGreaterThan(0);
        expect(rect.clip.split(",")).toHaveLength(34);
      }
    }
    applyPose(camera, sectionPose(section, aspect, 0.65));
    for (const point of points) {
      project(point);
      expect(Math.abs(point.clone().project(camera).y)).toBeLessThanOrEqual(0.650001);
    }
  });
});
