import { sceneObjects, type SceneObjectId } from "../config/sceneObjects.ts";
import { ErrorBoundary } from "../ui/ErrorBoundary.tsx";
import { clearAssets } from "./assets.ts";
import { CameraRig } from "./CameraRig.tsx";
import { Highlights } from "./interaction/Highlight.tsx";
import { HintLabels } from "./interaction/HintLabels.tsx";
import { HitZones } from "./interaction/HitZones.tsx";
import { RoomLighting } from "./lighting/RoomLighting.tsx";
import { Prop } from "./Prop.tsx";
import { Chair } from "./props/Chair.tsx";
import { HeroBook } from "./props/HeroBook.tsx";
import { Branch, Cat, Lantern, Monitor } from "./props/idle.tsx";
import { SwitchOLED } from "./props/SwitchOLED.tsx";
import { StickyNote } from "./props/StickyNote.tsx";

const moving: Partial<Record<SceneObjectId, typeof Prop>> = {
  branch: Branch,
  cat: Cat,
  chair: Chair,
  hero_book: HeroBook,
  lantern: Lantern,
  monitor: Monitor,
  switch_oled: SwitchOLED,
  sticky_note: StickyNote,
};

export function Scene() {
  return (
    <>
      <CameraRig />
      <RoomLighting />
      {sceneObjects.map((object) => {
        const Item = moving[object.id] ?? Prop;
        const { id, model, required } = object;
        return (
          <ErrorBoundary
            key={id}
            required={required}
            retry={() => clearAssets(model)}
          >
            <Item {...object} />
          </ErrorBoundary>
        );
      })}
      <HitZones />
      <Highlights />
      <HintLabels />
    </>
  );
}
