import { create } from "zustand";

interface SceneOptions {
  dockColor: "black" | "white";
}

/** The starting values. `?debug` can change them until the page reloads. */
export const useSceneOptions = create<SceneOptions>(() => ({
  dockColor: "black",
}));
