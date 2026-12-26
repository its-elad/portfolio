import { readdirSync, readFileSync } from "node:fs";
import { basename, join } from "node:path";
import { Box3, Mesh, Vector3 } from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { MeshoptDecoder } from "three/addons/libs/meshopt_decoder.module.js";
import { expect, test } from "vitest";
import { getObject, sceneObjects } from "../config/sceneObjects.ts";
import { materials } from "./materials.ts";
import { surfaceOutline } from "./camera.ts";

interface Gltf {
  nodes: { name?: string; children?: number[]; mesh?: number; translation?: number[] }[];
  scenes: { nodes: number[] }[];
  meshes: { primitives: { material?: number }[] }[];
  materials?: { name: string }[];
  images?: unknown[];
}

function readGlb(file: string): Gltf {
  const data = readFileSync(file);
  const jsonLength = data.readUInt32LE(12);
  return JSON.parse(data.toString("utf8", 20, 20 + jsonLength));
}

const folder = join(import.meta.dirname, "../../public/models");
const files = readdirSync(folder).filter((file) => file.endsWith(".glb"));

test("every configured model is shipped", () => {
  for (const { id, model } of sceneObjects) {
    expect(model).toBe(`models/${id}.glb`);
    expect(files).toContain(`${id}.glb`);
  }
});

test.each(sceneObjects)("$id matches its configured size", async ({ model, size }) => {
  const loader = new GLTFLoader();
  loader.setMeshoptDecoder(MeshoptDecoder);
  const binary = Uint8Array.from(readFileSync(join(folder, "..", model))).buffer;
  const { scene } = await loader.parseAsync(binary, "");
  scene.updateMatrixWorld(true);
  const actual = new Box3().setFromObject(scene).getSize(new Vector3());
  // Blender holds props to 1 mm and compression adds a little, so a bigger gap means the config is stale.
  for (const [axis, value] of actual.toArray().entries()) {
    expect(Math.abs(value - size[axis]!), `axis ${axis}`).toBeLessThanOrEqual(0.005);
  }
});

test("the hero book keeps both page stacks and their children on the spine hinge", () => {
  const { nodes } = readGlb(join(folder, "hero_book.glb"));
  for (const [side, parts] of [
    ["left", ["cover_back"]],
    ["right", ["cover_front", "page_flip"]],
  ] as const) {
    const pages = nodes.find(({ name }) => name === `pages_${side}`);
    const [x, y, z] = pages?.translation ?? [];
    expect(x).toBeCloseTo(0);
    expect(y).toBeCloseTo(0.13);
    expect(z).toBeCloseTo(0.09);
    const children = pages?.children?.map((index) => nodes[index]?.name);
    expect(children).toEqual(expect.arrayContaining([...parts]));
  }
});

test("the hero book's paper moves with the pages, not with the binding", () => {
  const gltf = readGlb(join(folder, "hero_book.glb"));
  for (const name of ["pages_left_mesh", "page_flip_mesh", "spine_mesh"]) {
    const mesh = gltf.nodes.find((node) => node.name === name)?.mesh;
    expect(mesh, name).toBeDefined();
    const names = gltf.meshes[mesh!]?.primitives.map(({ material }) =>
      material === undefined ? undefined : gltf.materials?.[material]?.name,
    );
    if (name === "spine_mesh") expect(names, name).not.toContain("M_book_paper");
    else expect(names, name).toContain("M_book_paper");
  }
});

test("only the Switch dock uses the toggleable finish", () => {
  const { nodes, meshes, materials } = readGlb(join(folder, "switch_oled.glb"));
  const dockMeshes = nodes.filter(({ mesh }) =>
    mesh !== undefined &&
    meshes[mesh]?.primitives.some(({ material }) =>
      material !== undefined && materials?.[material]?.name === "M_dock",
    ),
  );
  expect(dockMeshes.map(({ name }) => name)).toEqual(["dock_mesh"]);
});

test("each 3DS screen moves with its half of the shell", () => {
  const { nodes } = readGlb(join(folder, "new_3ds.glb"));
  for (const [shell, screen] of [["base", "screen_bottom"], ["lid", "screen_top"]]) {
    const children = nodes.find(({ name }) => name === shell)?.children;
    expect(children?.map((index) => nodes[index]?.name)).toContain(screen);
  }
});

test("the project overlay follows the exported monitor glass curve", async () => {
  const loader = new GLTFLoader();
  loader.setMeshoptDecoder(MeshoptDecoder);
  const binary = Uint8Array.from(
    readFileSync(join(folder, "monitor.glb")),
  ).buffer;
  const { scene } = await loader.parseAsync(binary, "");
  scene.updateMatrixWorld(true);
  const screen = scene.getObjectByName("screen_mesh");
  if (!(screen instanceof Mesh)) throw new Error("Monitor screen mesh is missing");

  const positions = screen.geometry.getAttribute("position");
  const monitorPosition = new Vector3(...getObject("monitor").position);
  const vertices = Array.from({ length: positions.count }, (_, index) =>
    screen
      .localToWorld(
        new Vector3(
          positions.getX(index),
          positions.getY(index),
          positions.getZ(index),
        ),
      )
      .add(monitorPosition),
  );
  const outline = surfaceOutline("projects", 1);

  expect(outline).toHaveLength(34);
  for (const point of outline) {
    const nearest = Math.min(...vertices.map((vertex) => vertex.distanceTo(point)));
    expect(nearest).toBeLessThan(0.001);
  }
});

test("the cat's ears follow its head and all moving parts follow the body", () => {
  const { nodes } = readGlb(join(folder, "cat.glb"));
  for (const [parent, parts] of [
    ["cat", ["body"]],
    ["body", ["head", "tail"]],
    ["head", ["ear_left", "ear_right"]],
  ] as const) {
    const children = nodes.find(({ name }) => name === parent)?.children;
    expect(children?.map((index) => nodes[index]?.name)).toEqual(expect.arrayContaining([...parts]));
  }
});

test.each(files)("%s survived compression and fits the website", (file) => {
  const gltf = readGlb(join(folder, file));
  const roots = gltf.scenes[0]?.nodes.map((index) => gltf.nodes[index]?.name);
  expect(roots).toEqual([basename(file, ".glb")]);

  for (const { name } of gltf.materials ?? []) {
    expect(Object.keys(materials)).toContain(name);
  }
  expect(gltf.images ?? []).toEqual([]);

  // Compression rescales mesh nodes, so a named part must not hold its own mesh.
  for (const node of gltf.nodes) {
    if (node.mesh !== undefined) expect(node.name).toMatch(/_mesh$/);
  }
});
