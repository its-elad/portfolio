import type { ThreeEvent } from "@react-three/fiber";
import { sceneObjects } from "../../config/sceneObjects.ts";
import { isTouch } from "../../lib/device.ts";
import { useViewStore, type Section } from "../../state/useViewStore.ts";

const zones = sceneObjects.flatMap(({ action, size, position: [x, y, z] }) =>
  action ? [{ action, size, position: [x, y + size[1] / 2, z] as const }] : [],
);

/** Where zones overlap, the one whose center is nearest the pointer wins. */
function nearestAction({ intersections, ray }: ThreeEvent<MouseEvent>) {
  const distance = ({ eventObject }: (typeof intersections)[number]) =>
    ray.distanceSqToPoint(eventObject.position);
  const nearest = intersections.reduce((best, hit) =>
    distance(hit) < distance(best) ? hit : best,
  );
  return nearest.eventObject.userData.action as Section;
}

/** Invisible boxes, larger than the objects, that make them easy to hit. */
export function HitZones() {
  const isRoom = useViewStore(({ view }) => view === "room");
  if (!isRoom) return null;

  const [scale, smallest] = isTouch() ? [1.8, 0.5] : [1.3, 0.15]; // m, 0.5 is about 44 px on a phone
  const { openProjects, openAbout } = useViewStore.getState();

  return zones.map(({ action, size, position }) => (
    <mesh
      key={action}
      position={[...position]}
      userData={{ action }}
      visible={false}
      onPointerMove={(event) => {
        event.stopPropagation();
        if (event.pointerType === "mouse")
          useViewStore.setState({ hovered: nearestAction(event) });
      }}
      onPointerOut={() => useViewStore.setState({ hovered: null })}
      onClick={(event) => {
        event.stopPropagation();
        if (nearestAction(event) === "projects") openProjects();
        else openAbout();
      }}
    >
      <boxGeometry
        args={[
          Math.max(size[0] * scale, smallest),
          Math.max(size[1] * scale, smallest),
          Math.max(size[2] * scale, smallest),
        ]}
      />
    </mesh>
  ));
}
