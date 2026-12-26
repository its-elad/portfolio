import { useGLTF, useTexture } from "@react-three/drei";
import { useMemo } from "react";
import { Mesh, type Material } from "three";
import { applyPalette, materials } from "./materials.ts";

export const paletteUrl = `${import.meta.env.BASE_URL}textures/palette.png`;
export const modelUrl = (model: string) => import.meta.env.BASE_URL + model;

const sharedMaterials: Readonly<Record<string, Material | undefined>> = materials;

export function useProp(model: string) {
  const { scene } = useGLTF(modelUrl(model), false);
  useTexture(paletteUrl, applyPalette);

  return useMemo(() => {
    scene.traverse((node) => {
      if (!(node instanceof Mesh)) return;
      if (Array.isArray(node.material)) throw new Error(`${model} has an unexpected material array`);
      const { name } = node.material;
      const shared = sharedMaterials[name];
      if (!shared) throw new Error(`${model} uses unknown material "${name}"`);
      node.material = shared;
      node.receiveShadow = name !== "M_screen";
      node.castShadow = node.receiveShadow && name !== "M_shoji_paper";
      // Use the dock and 3DS shell for device shadows in the room view.
      if (model === "models/switch_oled.glb") node.castShadow = name === "M_dock";
      if (model === "models/new_3ds.glb") {
        node.castShadow = node.parent?.name === "base" || node.parent?.name === "lid";
      }
    });
    return scene;
  }, [scene, model]);
}

/** Forgets a failed download, so the next render tries again. */
export function clearAssets(model: string) {
  useGLTF.clear(modelUrl(model));
  useTexture.clear(paletteUrl);
}
