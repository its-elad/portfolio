import { useFrame } from "@react-three/fiber";
import { useCallback, useLayoutEffect, useRef } from "react";
import type { Group, Object3D } from "three";
import type { SceneObject } from "../../config/sceneObjects.ts";
import { timeOfDay } from "../../config/timeOfDay.ts";
import { useTimeStore } from "../../state/useTimeStore.ts";
import { useViewStore } from "../../state/useViewStore.ts";
import { bookHalf, bookPose, motion } from "../motion.ts";
import { useProp } from "../assets.ts";
import { bookPaper } from "../materials.ts";

const [width, height] = bookHalf;

export function HeroBook({ model }: SceneObject) {
  const object = useProp(model);
  const phase = useTimeStore((state) => state.phase);
  useLayoutEffect(() => {
    bookPaper.color.set(timeOfDay[phase].paper);
  }, [phase]);
  const book = useRef<Group>(null);
  const pages = useRef<{ left: Object3D; right: Object3D; spine: Object3D; spineZ: number }>(null);
  const bindPages = useCallback((mounted: Object3D | null) => {
    if (!mounted) {
      pages.current = null;
      return;
    }
    const part = (name: string) => {
      const node = mounted.getObjectByName(name);
      if (!node) throw new Error(`${model} is missing "${name}"`);
      return node;
    };
    const spine = part("spine");
    pages.current = { left: part("pages_left"), right: part("pages_right"), spine, spineZ: spine.position.z };
  }, [model]);

  useFrame(() => {
    const isMoving = useViewStore.getState().section === "about";
    const pose = bookPose(isMoving ? motion.progress : 0);
    book.current?.position.copy(pose.position);
    book.current?.quaternion.copy(pose.quaternion);
    if (pages.current) {
      const angle = pose.fold - Math.PI / 2;
      pages.current.left.rotation.y = angle;
      pages.current.right.rotation.y = -angle;
      // The binding drops behind the spread instead of sitting on top of the paper.
      pages.current.spine.position.z = pages.current.spineZ - Math.sin(angle) * 0.01;
    }
  });

  return (
    <group ref={book}>
      {/* The GLB is exported closed, with its spine facing out. */}
      <group rotation-y={Math.PI}>
        <primitive ref={bindPages} object={object} position={[0, -height / 2, -width / 2]} />
      </group>
    </group>
  );
}
