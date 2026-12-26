import { Canvas } from "@react-three/fiber";
import { Suspense } from "react";
import { NeutralToneMapping } from "three";
import { isDebug, isTouch } from "../lib/device.ts";
import { DebugStats } from "../ui/DebugPanel.tsx";
import { useViewStore } from "../state/useViewStore.ts";
import { FOV } from "./camera.ts";
import { Scene } from "./Scene.tsx";

export function RoomCanvas() {
  const hovered = useViewStore((state) => state.hovered);
  const isOpen = useViewStore((state) => state.view === "open");
  return (
    <Canvas
      shadows="percentage"
      gl={{ toneMapping: NeutralToneMapping }}
      // Under an open panel nothing moves, so frames are drawn only when something asks.
      frameloop={isOpen ? "demand" : "always"}
      camera={{ fov: FOV, near: 0.1, far: 60 }}
      dpr={[1, isTouch() ? 1.5 : 2]}
      role="img"
      aria-label="A small Japanese study with a desk, a monitor and shelves full of books, plants and models"
      style={{
        cursor: hovered ? "pointer" : "auto",
        touchAction: "none",
        userSelect: "none",
      }}
      onPointerMissed={() => {
        const { view, goHome } = useViewStore.getState();
        if (view === "open") goHome();
      }}
    >
      <Suspense fallback={null}>
        <Scene />
      </Suspense>
      {isDebug && <DebugStats />}
    </Canvas>
  );
}
