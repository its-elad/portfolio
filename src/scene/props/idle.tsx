import { useFrame } from "@react-three/fiber";
import { useRef } from "react";
import { MathUtils, type Group, type Object3D } from "three";
import type { SceneObject } from "../../config/sceneObjects.ts";
import { screensaver } from "../materials.ts";
import { ambientPaused, randomTwitch } from "../motion.ts";
import { Prop } from "../Prop.tsx";

const { degToRad } = MathUtils;
const wave = (time: number, seconds: number, offset = 0) => Math.sin((time / seconds) * Math.PI * 2 + offset);

type Part = (name: string) => Object3D | undefined;

/** A model whose named parts move on their own. */
function idle(pose: (part: Part, time: number) => void) {
  return function Idle(object: SceneObject) {
    const group = useRef<Group>(null);
    useFrame(({ clock }) => {
      if (!ambientPaused()) pose((name) => group.current?.getObjectByName(name), clock.elapsedTime);
    });
    return (
      <group ref={group}>
        <Prop {...object} />
      </group>
    );
  };
}

export const Branch = idle((part, time) => {
  // The stem barely moves, so the leaf clusters stay attached to it.
  part("branch_main")?.rotation.set(degToRad(0.4) * wave(time, 6), 0, 0);
  part("leaves_a")?.rotation.set(degToRad(2) * wave(time, 6, 0.9), 0, degToRad(1.2) * wave(time, 4.3));
  part("leaves_b")?.rotation.set(degToRad(2) * wave(time, 6, 2.2), 0, degToRad(1.2) * wave(time, 5.1));
});

export const Lantern = idle((part, time) => {
  part("body")?.rotation.set(0, 0, degToRad(1) * wave(time, 7));
});

const ears = [
  ["ear_left", randomTwitch(16, 40)],
  ["ear_right", randomTwitch(16, 40)],
] as const;
const tailFlick = randomTwitch(12, 30, 0.7);

export const Cat = idle((part, time) => {
  part("body")?.scale.setScalar(1 + 0.0075 * (1 - Math.cos((time / 4) * Math.PI * 2)));
  for (const [name, twitch] of ears) part(name)?.rotation.set(0, 0, 0.35 * twitch(time));
  part("tail")?.rotation.set(0, 0.28 * tailFlick(time), 0);
});

export const Monitor = idle((_, time) => screensaver.update(time));
