import "@fontsource/kalam/400.css";
import { useThree } from "@react-three/fiber";
import { useEffect, useMemo } from "react";
import { CanvasTexture, SRGBColorSpace } from "three";
import type { SceneObject } from "../../config/sceneObjects.ts";
import { noteLines } from "../../content/note.ts";
import { Prop } from "../Prop.tsx";

function drawNote(texture: CanvasTexture) {
  const canvas = texture.image as HTMLCanvasElement;
  const context = canvas.getContext("2d");
  if (!context) throw new Error("Could not draw the sticky note");
  context.clearRect(0, 0, canvas.width, canvas.height);
  const lineHeight = Math.min(115, 750 / Math.max(noteLines.length, 1));
  context.font = `${lineHeight * 0.75}px Kalam, cursive`;
  context.fillStyle = "#342c26";
  context.textAlign = "center";
  context.textBaseline = "middle";
  noteLines.forEach((line, index) => {
    context.fillText(line, 512, 512 + (index - (noteLines.length - 1) / 2) * lineHeight, 850);
  });
  texture.needsUpdate = true;
}

export function StickyNote(object: SceneObject) {
  const invalidate = useThree((state) => state.invalidate);
  const texture = useMemo(() => {
    const canvas = document.createElement("canvas");
    canvas.width = canvas.height = 1024;
    const map = new CanvasTexture(canvas);
    map.colorSpace = SRGBColorSpace;
    return map;
  }, []);

  useEffect(() => {
    let active = true;
    const draw = () => {
      if (!active) return;
      drawNote(texture);
      invalidate();
    };
    draw();
    document.fonts.load("400 80px Kalam", noteLines.join(" ")).then(draw).catch((error: unknown) => {
      console.error("Could not load the sticky note font", error);
    });
    return () => {
      active = false;
      texture.dispose();
    };
  }, [invalidate, texture]);

  return (
    <group position={object.position} rotation-y={object.rotationY ?? 0}>
      <Prop {...object} position={[0, 0, 0]} rotationY={0} />
      <mesh position={[0, object.size[1] + 0.0005, 0]} rotation-x={-Math.PI / 2}>
        <planeGeometry args={[object.size[0], object.size[2]]} />
        <meshBasicMaterial map={texture} transparent depthWrite={false} toneMapped={false} />
      </mesh>
    </group>
  );
}
