import type { Section } from "../state/useViewStore.ts";

type Vec3 = [x: number, y: number, z: number];

export type SceneObjectId =
  | "room_shell"
  | "shoji_fixed"
  | "shoji_door"
  | "shelving"
  | "desk"
  | "lantern"
  | "branch"
  | "chair"
  | "zabuton"
  | "cat"
  | "tray_3ds"
  | "new_3ds"
  | "switch_oled"
  | "monitor"
  | "keyboard"
  | "sticky_note"
  | "mouse"
  | "mug"
  | "gba"
  | "retro_cases"
  | "books_stack"
  | "bonsai_small"
  | "lego_hogwarts"
  | "lego_monastery"
  | "fig_inkling"
  | "books_middle"
  | "plant_small"
  | "manga_row"
  | "hero_book"
  | "succulent"
  | "fig_frieren"
  | "fig_link"
  | "lego_otters"
  | "lego_xwing"
  | "books_top"
  | "cactus_pot"
  | "bonsai_medium"
  | "cactus_small"
  | "bonsai_large"
  | "lego_saturn_v";

export interface SceneObject {
  id: SceneObjectId;
  /** Path in public/. */
  model: string;
  /** Planned width, height and depth, before rotation. */
  size: Vec3;
  /** Bottom center. */
  position: Vec3;
  rotationY?: number;
  /** The room can't open without it. */
  required?: boolean;
  action?: Section;
}

const DESK = 0.72;
const CABINET = 0.75;
const MIDDLE = 1.4;
const TOP = 1.92;
const BOOKS_STACK = 0.2;

// prettier-ignore
export const sceneObjects: SceneObject[] = [
  // Room and furniture
  { id: "room_shell", model: "models/room_shell.glb", size: [3.992, 2.789, 3.7], position: [-0.05, -0.2, -0.05], required: true },
  { id: "shoji_fixed", model: "models/shoji_fixed.glb", size: [0.06, 2, 3.52], position: [-1.85, 0, 0] },
  { id: "shoji_door", model: "models/shoji_door.glb", size: [0.04, 2, 0.72], position: [-1.79, 0, 0.9] },
  { id: "shelving", model: "models/shelving.glb", size: [3.45, 1.92, 0.45], position: [-0.025, 0, -1.575] },
  { id: "desk", model: "models/desk.glb", size: [2.2, DESK, 0.85], position: [0.15, 0, -0.6] },
  { id: "lantern", model: "models/lantern.glb", size: [0.318, 0.468, 0.24], position: [-1.641, 1.98, -1.31] },
  { id: "branch", model: "models/branch.glb", size: [0.198, 0.55, 1.166], position: [-2.15, 1.25, 0] },

  // Floor
  { id: "chair", model: "models/chair.glb", size: [0.62, 1.15, 0.62], position: [-0.15, 0, 0.45], rotationY: Math.PI - 0.35 },
  { id: "zabuton", model: "models/zabuton.glb", size: [0.5, 0.08, 0.5], position: [-1.3, 0, 1.28] },
  { id: "cat", model: "models/cat.glb", size: [0.446, 0.166, 0.338], position: [-1.3, 0.08, 1.28], rotationY: 0.9 },
  { id: "tray_3ds", model: "models/tray_3ds.glb", size: [0.36, 0.051, 0.3], position: [-0.7, 0, 1.3], rotationY: 1.05 },
  { id: "new_3ds", model: "models/new_3ds.glb", size: [0.26, 0.157, 0.217], position: [-0.7, 0.04, 1.3], rotationY: 1.05 },

  // Desk
  { id: "switch_oled", model: "models/switch_oled.glb", size: [0.42, 0.2, 0.12], position: [-0.67, DESK, -0.7], rotationY: 0.6 },
  { id: "monitor", model: "models/monitor.glb", size: [1.25, 0.62, 0.22], position: [0.2, DESK, -0.85], required: true, action: "projects" },
  { id: "keyboard", model: "models/keyboard.glb", size: [0.68, 0.065, 0.26], position: [0.06, DESK, -0.47] },
  { id: "sticky_note", model: "models/sticky_note.glb", size: [0.18, 0.004, 0.18], position: [-0.56, DESK, -0.41], rotationY: 0.4, action: "note" },
  { id: "mouse", model: "models/mouse.glb", size: [0.25, 0.07, 0.26], position: [0.6, DESK, -0.47] },
  { id: "mug", model: "models/mug.glb", size: [0.195, 0.182, 0.143], position: [1.08, DESK, -0.8], rotationY: 0.35 },
  { id: "gba", model: "models/gba.glb", size: [0.3, 0.05, 0.2], position: [1, DESK, -0.5], rotationY: -0.25 },

  // Cabinet top
  { id: "retro_cases", model: "models/retro_cases.glb", size: [0.34, 0.235, 0.29], position: [-1.5, CABINET, -1.57] },
  { id: "books_stack", model: "models/books_stack.glb", size: [0.3, BOOKS_STACK, 0.22], position: [-1.12, CABINET, -1.57] },
  { id: "bonsai_small", model: "models/bonsai_small.glb", size: [0.336, 0.196, 0.168], position: [-1.12, CABINET + BOOKS_STACK, -1.57] },
  { id: "lego_hogwarts", model: "models/lego_hogwarts.glb", size: [0.508, 0.484, 0.361], position: [0.82, CABINET, -1.58] },
  { id: "lego_monastery", model: "models/lego_monastery.glb", size: [0.57, 0.469, 0.414], position: [1.405, CABINET, -1.575] },

  // Middle shelf
  { id: "fig_inkling", model: "models/fig_inkling.glb", size: [0.235, 0.286, 0.143], position: [-1.6, MIDDLE, -1.62] },
  { id: "books_middle", model: "models/books_middle.glb", size: [0.34, 0.27, 0.2], position: [-1.25, MIDDLE, -1.62] },
  { id: "plant_small", model: "models/plant_small.glb", size: [0.12, 0.19, 0.12], position: [-1, MIDDLE, -1.62] },
  { id: "manga_row", model: "models/manga_row.glb", size: [0.6, 0.24, 0.17], position: [-0.55, MIDDLE, -1.62] },
  { id: "hero_book", model: "models/hero_book.glb", size: [0.05, 0.26, 0.18], position: [-0.2, MIDDLE, -1.6], required: true, action: "about" },
  { id: "succulent", model: "models/succulent.glb", size: [0.227, 0.228, 0.234], position: [-0.03, MIDDLE, -1.62] },
  { id: "fig_frieren", model: "models/fig_frieren.glb", size: [0.184, 0.272, 0.144], position: [0.2, MIDDLE, -1.6] },
  { id: "fig_link", model: "models/fig_link.glb", size: [0.192, 0.284, 0.176], position: [0.53, MIDDLE, -1.6] },
  { id: "lego_otters", model: "models/lego_otters.glb", size: [0.355, 0.155, 0.27], position: [0.9, MIDDLE, -1.62] },
  { id: "lego_xwing", model: "models/lego_xwing.glb", size: [0.376, 0.18, 0.352], position: [1.4, MIDDLE, -1.55], rotationY: -0.3 },

  // Top shelf
  { id: "books_top", model: "models/books_top.glb", size: [0.75, 0.3, 0.2], position: [-1.35, TOP, -1.65] },
  { id: "cactus_pot", model: "models/cactus_pot.glb", size: [0.182, 0.241, 0.182], position: [-0.86, TOP, -1.65] },
  { id: "bonsai_medium", model: "models/bonsai_medium.glb", size: [0.378, 0.287, 0.182], position: [-0.56, TOP, -1.65] },
  { id: "cactus_small", model: "models/cactus_small.glb", size: [0.12, 0.19, 0.12], position: [-0.29, TOP, -1.65] },
  { id: "bonsai_large", model: "models/bonsai_large.glb", size: [0.432, 0.416, 0.208], position: [0.05, TOP, -1.65] },
  { id: "lego_saturn_v", model: "models/lego_saturn_v.glb", size: [1.002, 0.204, 0.156], position: [1.05, TOP, -1.65] },
];

export function getObject(id: string) {
  const object = sceneObjects.find((candidate) => candidate.id === id);
  if (!object) throw new Error(`No scene object named "${id}"`);
  return object;
}
