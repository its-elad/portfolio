import { useFrame } from "@react-three/fiber";
import { useRef } from "react";
import type { Group } from "three";
import type { SceneObject } from "../../config/sceneObjects.ts";
import { useViewStore } from "../../state/useViewStore.ts";
import { chairRotation, motion } from "../motion.ts";
import { Prop } from "../Prop.tsx";

export function Chair(object: SceneObject) {
  const group = useRef<Group>(null);
  useFrame(() => {
    const isMoving = useViewStore.getState().section === "projects";
    const rotationY = chairRotation(isMoving ? motion.progress : 0);
    group.current?.rotation.set(0, rotationY, 0);
  });
  return (
    <group ref={group} position={object.position}>
      <Prop {...object} position={[0, 0, 0]} rotationY={0} />
    </group>
  );
}
