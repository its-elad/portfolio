import type { SceneObject } from "../config/sceneObjects.ts";
import { useProp } from "./assets.ts";

export function Prop({
  model,
  position,
  rotationY = 0,
}: SceneObject) {
  const object = useProp(model);
  return (
    <primitive object={object} position={position} rotation-y={rotationY} />
  );
}
