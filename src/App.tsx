import { lazy, Suspense, useEffect } from "react";
import { timeOfDay } from "./config/timeOfDay.ts";
import { profile } from "./content/profile.ts";
import { isDebug } from "./lib/device.ts";
import { connectLinks } from "./lib/links.ts";
import { useTimeStore } from "./state/useTimeStore.ts";
import { useViewStore } from "./state/useViewStore.ts";
import { BookPages } from "./ui/about/BookPages.tsx";
import { ErrorBoundary } from "./ui/ErrorBoundary.tsx";
import { LoadingScreen } from "./ui/LoadingScreen.tsx";
import { DeveloperOS } from "./ui/projects/DeveloperOS.tsx";
import { QuickBar } from "./ui/QuickBar.tsx";
import { SimpleVersion } from "./ui/SimpleVersion.tsx";

const has3d =
  typeof WebGL2RenderingContext !== "undefined" &&
  document.createElement("canvas").getContext("webgl2") !== null;
const RoomCanvas = lazy(async () => {
  const { RoomCanvas } = await import("./scene/RoomCanvas.tsx");
  return { default: RoomCanvas };
});
const DebugPanel = lazy(async () => {
  const { DebugPanel } = await import("./ui/DebugPanel.tsx");
  return { default: DebugPanel };
});
export default function App() {
  const isLoading = useViewStore(({ view }) => view === "loading");
  const phase = useTimeStore((state) => state.phase);
  const auto = useTimeStore((state) => state.auto);

  useEffect(connectLinks, []);
  useEffect(() => {
    if (isLoading || !auto) return;
    let previous = performance.now();
    const timer = window.setInterval(() => {
      const now = performance.now();
      // The day holds still in a hidden tab and under an open panel.
      if (!document.hidden && useViewStore.getState().view !== "open") {
        useTimeStore.getState().advance((now - previous) / 1000);
      }
      previous = now;
    }, 50);
    return () => window.clearInterval(timer);
  }, [isLoading, auto]);
  useEffect(() => {
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape") useViewStore.getState().goHome();
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, []);

  return (
    <main
      className="relative h-dvh overflow-hidden bg-[radial-gradient(ellipse_at_48%_26%,#fff1df22,transparent_58%,#261a171c)] transition-colors duration-500"
      style={{ backgroundColor: timeOfDay[phase].background }}
    >
      <h1 className="sr-only">
        {profile.name}, {profile.title}
      </h1>
      {has3d ? (
        <ErrorBoundary fallback={<SimpleVersion />}>
          <Suspense fallback={null}>
            <RoomCanvas />
          </Suspense>
        </ErrorBoundary>
      ) : (
        <SimpleVersion />
      )}
      {!isLoading && (
        <>
          <QuickBar />
          <DeveloperOS />
          <BookPages />
          {isDebug && (
            <Suspense fallback={null}>
              <DebugPanel />
            </Suspense>
          )}
        </>
      )}
      {has3d && <LoadingScreen />}
    </main>
  );
}
