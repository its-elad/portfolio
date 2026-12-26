import { useLayoutEffect } from "react";
import type { SceneObject } from "../../config/sceneObjects.ts";
import { useSceneOptions } from "../../config/sceneOptions.ts";
import { materials } from "../materials.ts";
import { Prop } from "../Prop.tsx";

export function SwitchOLED(object: SceneObject) {
  const dockColor = useSceneOptions((options) => options.dockColor);
  useLayoutEffect(() => {
    materials.M_dock.color.set(dockColor === "white" ? "#f4f1ec" : "#33302e");
  }, [dockColor]);
  return <Prop {...object} />;
}
