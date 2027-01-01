import { useFrame, useThree } from "@react-three/fiber";
import { useEffect, useRef } from "react";
import { MathUtils, type PerspectiveCamera } from "three";
import { prefersReducedMotion } from "../lib/device.ts";
import { useViewStore, type Section } from "../state/useViewStore.ts";
import {
  applyPose,
  applyZoom,
  blendPoses,
  noZoom,
  orbitLimits,
  projectPanel,
  roomAngles,
  roomPose,
  sectionPose,
  zoomAbout,
} from "./camera.ts";
import { durations, motion } from "./motion.ts";

const { clamp, damp, degToRad, lerp, smootherstep } = MathUtils;

const DRAG_THRESHOLD = 6; // px
const DRAG_SPEED = degToRad(0.2); // per px
const PARALLAX = { azimuth: degToRad(2), elevation: degToRad(1) };
const SMOOTHING = 8;
const WHEEL_SPEED = 0.0015; // per px
const TRACKPAD_PINCH_SPEED = 0.01;

/** Moves the camera, and is the clock for every movement between views. */
export function CameraRig() {
  const canvas = useThree((state) => state.gl.domElement);
  const goal = useRef({ ...roomAngles });
  const parallax = useRef({ azimuth: 0, elevation: 0 });
  const current = useRef({ ...roomAngles });
  const zoomGoal = useRef(noZoom);
  const zoom = useRef({ ...noZoom });
  const lastProjection = useRef("");
  const clearance = useRef({ width: 0, height: 0, section: null as Section | null, limit: 1 });

  useEffect(() => {
    const container = canvas.closest("main");
    let start: { x: number; y: number } | null = null;
    let last = { x: 0, y: 0 };
    let dragged = false;
    let panning = false;
    let panEndedAt = -Infinity;
    const pointers = new Map<number, { x: number; y: number }>();

    const share = ({ x, y }: { x: number; y: number }) => {
      const rect = canvas.getBoundingClientRect();
      return { x: (x - rect.left) / rect.width, y: (y - rect.top) / rect.height };
    };

    const zoomBy = (factor: number, from: { x: number; y: number }, to = from) => {
      if (useViewStore.getState().view !== "room") return;
      zoomGoal.current = zoomAbout(zoomGoal.current, factor, share(from), share(to));
      if (zoomGoal.current.scale > 1) useViewStore.setState({ orbited: true });
    };

    /** The first two fingers: the gap between them and the point halfway. */
    const pinch = () => {
      const [a, b] = [...pointers.values()];
      return {
        gap: Math.max(Math.hypot(a!.x - b!.x, a!.y - b!.y), 1),
        middle: { x: (a!.x + b!.x) / 2, y: (a!.y + b!.y) / 2 },
      };
    };

    const onDown = (event: PointerEvent) => {
      const rightButton = event.pointerType === "mouse" && event.button === 2;
      if (event.button !== 0 && !rightButton) return;
      const point = { x: event.clientX, y: event.clientY };
      // A new first finger means all earlier ones are gone, even if their release was missed.
      if (event.isPrimary) pointers.clear();
      pointers.set(event.pointerId, point);
      if (event.isPrimary) {
        start = last = point;
        dragged = false;
        panning = rightButton;
        if (panning) canvas.setPointerCapture(event.pointerId);
      } else if (pointers.size === 2) {
        // A pinch is never a click or an orbit, even after one finger lifts.
        start = null;
        dragged = true;
        for (const id of pointers.keys()) canvas.setPointerCapture(id);
      }
    };

    const onMove = (event: PointerEvent) => {
      const { clientX: x, clientY: y } = event;
      if (pointers.has(event.pointerId)) {
        const before = pointers.size > 1 ? pinch() : null;
        pointers.set(event.pointerId, { x, y });
        if (before) {
          const after = pinch();
          zoomBy(after.gap / before.gap, before.middle, after.middle);
          return;
        }
      }
      if (!event.isPrimary) return;
      if (!start) {
        if (event.pointerType !== "mouse" || prefersReducedMotion()) return;
        parallax.current = {
          azimuth: (x / canvas.clientWidth - 0.5) * 2 * PARALLAX.azimuth,
          elevation: (0.5 - y / canvas.clientHeight) * 2 * PARALLAX.elevation,
        };
        return;
      }
      if (panning) {
        zoomBy(1, last, { x, y });
        last = { x, y };
        return;
      }
      if (!dragged && Math.hypot(x - start.x, y - start.y) > DRAG_THRESHOLD) {
        dragged = true;
        canvas.setPointerCapture(event.pointerId);
      }
      if (dragged && useViewStore.getState().view === "room") {
        const { azimuth, elevation } = goal.current;
        goal.current = {
          azimuth: clamp(
            azimuth - (x - last.x) * DRAG_SPEED,
            ...orbitLimits.azimuth,
          ),
          elevation: clamp(
            elevation + (y - last.y) * DRAG_SPEED,
            ...orbitLimits.elevation,
          ),
        };
        useViewStore.setState({ orbited: true });
      }
      last = { x, y };
    };

    const onUp = (event: PointerEvent) => {
      pointers.delete(event.pointerId);
      if (event.isPrimary) start = null;
      if (panning && event.button === 2) panEndedAt = event.timeStamp;
    };

    // Holding the right button pans, so no browser menu on the room, or right after a pan
    // that was released over something else.
    const onContextMenu = (event: MouseEvent) => {
      if (event.target === canvas || event.timeStamp - panEndedAt < 100) event.preventDefault();
    };

    const onWheel = (event: WheelEvent) => {
      event.preventDefault(); // a trackpad pinch would otherwise zoom the page
      const speed = event.ctrlKey ? TRACKPAD_PINCH_SPEED : WHEEL_SPEED;
      zoomBy(Math.exp(clamp(-event.deltaY * speed, -0.25, 0.25)), { x: event.clientX, y: event.clientY });
    };

    // The scene listens on the canvas's parent, so a drag never reaches it.
    const onClick = (event: MouseEvent) => {
      if (dragged) event.stopPropagation();
    };

    const listeners = new AbortController();
    const { signal } = listeners;
    canvas.addEventListener("pointerdown", onDown, { signal });
    canvas.addEventListener("pointermove", onMove, { signal });
    canvas.addEventListener("pointerup", onUp, { signal });
    canvas.addEventListener("pointercancel", onUp, { signal });
    canvas.addEventListener("click", onClick, { signal });
    canvas.addEventListener("wheel", onWheel, { passive: false, signal });
    window.addEventListener("contextmenu", onContextMenu, { signal });

    const unsubscribe = useViewStore.subscribe((state, previous) => {
      if (previous.orbited && !state.orbited) {
        goal.current = { ...roomAngles };
        zoomGoal.current = noZoom;
      }
      // With reduced motion the camera jumps, so a short fade covers the change.
      if (
        prefersReducedMotion() && state.view !== previous.view &&
        (state.view === "opening" || state.view === "closing")
      ) {
        canvas.animate([{ opacity: 0 }, { opacity: 1 }], 250);
      }
    });

    return () => {
      listeners.abort();
      unsubscribe();
      for (const key of ["left", "top", "width", "height", "curve", "clip"]) {
        container?.style.removeProperty(`--projected-${key}`);
      }
      lastProjection.current = "";
    };
  }, [canvas]);

  useFrame(({ camera, size }, frameTime) => {
    // A long pause, such as a hidden tab, must not skip the movement.
    const delta = Math.min(frameTime, 0.1);
    const { view, section, arrived } = useViewStore.getState();
    const reduced = prefersReducedMotion();

    if (section && (view === "opening" || view === "closing")) {
      const end = view === "opening" ? 1 : 0;
      const step = reduced ? 1 : delta / durations[section];
      motion.progress = clamp(motion.progress + (end ? step : -step), 0, 1);
      if (motion.progress === end) arrived();
    } else if (view === "loading") {
      arrived();
    }

    const smoothing = reduced ? 1000 : SMOOTHING;
    for (const angle of ["azimuth", "elevation"] as const) {
      const wanted = clamp(
        goal.current[angle] + parallax.current[angle],
        ...orbitLimits[angle],
      );
      current.current[angle] = damp(
        current.current[angle],
        wanted,
        smoothing,
        delta,
      );
    }

    const aspect = size.width / size.height;
    const room = roomPose(current.current, aspect);
    const perspective = camera as PerspectiveCamera;
    if (section && (
      clearance.current.width !== size.width || clearance.current.height !== size.height ||
      clearance.current.section !== section
    )) {
      const bar = canvas.closest("main")?.querySelector('[aria-label="Quick access"]');
      if (bar) {
        const rect = bar.getBoundingClientRect();
        const canvasTop = canvas.getBoundingClientRect().top;
        const barTop = rect.top - canvasTop;
        const reserved = barTop < size.height / 2 ? rect.bottom - canvasTop : size.height - barTop;
        clearance.current = {
          width: size.width, height: size.height, section,
          limit: Math.max(0.1, 1 - 2 * (reserved + 8) / size.height),
        };
      }
    } else if (!section) {
      clearance.current.section = null;
    }
    applyPose(
      perspective,
      section
        ? blendPoses(
            room,
            sectionPose(section, aspect, clearance.current.limit),
            smootherstep(motion.progress, 0, 1),
          )
        : room,
    );
    for (const key of ["scale", "x", "y"] as const) {
      zoom.current[key] = damp(zoom.current[key], zoomGoal.current[key], smoothing, delta);
    }
    // The zoom eases away on the way to a section, whose page needs the whole canvas.
    const opened = section ? smootherstep(motion.progress, 0, 1) : 0;
    const { scale, x, y } = zoom.current;
    applyZoom(
      perspective,
      { scale: lerp(scale, 1, opened), x: lerp(x, 0, opened), y: lerp(y, 0, opened) },
      size.width,
      size.height,
    );
    if (!section || section === "note" || motion.progress !== 1) return;
    const key = `${section}:${size.width}:${size.height}:${perspective.zoom}:${clearance.current.limit}`;
    if (lastProjection.current === key) return;
    const container = canvas.closest("main");
    if (!container) return;
    perspective.updateMatrixWorld();
    const { clip, ...rect } = projectPanel(section, perspective, size.width, size.height);
    for (const [name, value] of Object.entries(rect)) {
      container.style.setProperty(`--projected-${name}`, `${value}px`);
    }
    container.style.setProperty("--projected-clip", clip || "none");
    lastProjection.current = key;
  });

  return null;
}
