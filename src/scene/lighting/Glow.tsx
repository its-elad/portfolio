import { useFrame } from "@react-three/fiber";
import { useRef } from "react";
import { AdditiveBlending, type SpriteMaterial } from "three";
import { NOT_SOLID } from "./AmbientOcclusion.tsx";
import { radialTexture } from "./radialTexture.ts";

const halo = radialTexture(255, 2);

/** A soft additive halo: bloom on one object, without blurring the whole picture. */
export function Glow({
  position,
  scale,
  color,
  update,
}: {
  position: [number, number, number];
  scale: [number, number];
  color: string;
  update: (material: SpriteMaterial, delta: number, time: number) => void;
}) {
  const material = useRef<SpriteMaterial>(null);
  useFrame(({ clock }, delta) => {
    if (!material.current) return;
    update(material.current, delta, clock.elapsedTime);
    material.current.visible = material.current.opacity > 0.005; // saves the draw call
  });
  return (
    <sprite position={position} scale={[...scale, 1]} layers={NOT_SOLID}>
      <spriteMaterial
        ref={material}
        map={halo}
        color={color}
        opacity={0}
        transparent
        depthWrite={false}
        depthTest={false}
        blending={AdditiveBlending}
      />
    </sprite>
  );
}
