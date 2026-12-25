import { useEffect, useRef } from "react";
import { projects } from "../../content/projects.ts";
import { useViewStore } from "../../state/useViewStore.ts";
import { CloseButton } from "../CloseButton.tsx";
import { Panel } from "../Panel.tsx";
import { ProjectView } from "./ProjectView.tsx";
import { nextProject } from "./projectNavigation.ts";

const SWIPE = 50; // px

function step(from: number, by: number) {
  const next = nextProject(projects, from, by);
  if (next) useViewStore.getState().openProjects(next.id);
}

export function DeveloperOS() {
  const projectId = useViewStore((state) => state.projectId);
  const isOpen = useViewStore(
    ({ view, section }) => view === "open" && section === "projects",
  );
  const found = projects.findIndex(({ id }) => id === projectId);
  const index = Math.max(found, 0);
  const project = projects[index];
  const page = useRef<HTMLElement>(null);
  const tabs = useRef<HTMLUListElement>(null);
  const swipe = useRef({ x: 0, y: 0 });

  useEffect(() => {
    if (!isOpen) return;
    const onKeyDown = (event: KeyboardEvent) => {
      // Alt and arrow is the browser's own Back.
      if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey)
        return;
      if (event.key === "ArrowLeft") step(index, -1);
      else if (event.key === "ArrowRight") step(index, 1);
      else return;
      event.preventDefault();
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [isOpen, index]);

  useEffect(() => {
    page.current?.scrollTo(0, 0);
    const tab = tabs.current?.children[index] as HTMLElement | undefined;
    tabs.current?.scrollTo({ left: (tab?.offsetLeft ?? 0) - 48 });
  }, [index]);

  return (
    <Panel
      section="projects"
      label="Projects"
      className="panel-sheet @container flex flex-col overflow-hidden bg-screen text-mist scheme-dark"
    >
      <header className="flex shrink-0 items-center gap-3 bg-raised px-4 font-mono text-sm">
        <span aria-hidden="true" className="flex gap-1.5">
          <span className="size-3 rounded-full bg-lantern" />
          <span className="size-3 rounded-full bg-gold" />
          <span className="size-3 rounded-full bg-sky" />
        </span>
        <span className="min-w-0 flex-1 truncate" translate="no">
          ~/projects/{project?.id}
        </span>
        <span aria-live="polite" className="sr-only">
          {isOpen && project?.title}
        </span>
        <CloseButton className="hover:bg-mist/15" />
      </header>

      <div className="flex min-h-0 flex-1 flex-col @2xl:flex-row">
        <nav
          aria-label="Project list"
          className="flex shrink-0 flex-col border-mist/10 max-@2xl:border-b @2xl:w-56 @2xl:border-r"
        >
          <ul
            ref={tabs}
            className="relative flex min-h-0 gap-1 overflow-auto overscroll-contain p-2 @2xl:flex-1 @2xl:flex-col"
          >
            {projects.map(({ id, title }) => (
              <li key={id} className="shrink-0 max-@2xl:max-w-48">
                <button
                  type="button"
                  aria-current={id === project?.id || undefined}
                  onClick={() => useViewStore.getState().openProjects(id)}
                  className="min-h-11 w-full cursor-pointer truncate rounded-lg px-3 text-left transition-colors hover:bg-mist/10 aria-[current]:bg-raised aria-[current]:text-gold"
                >
                  {title}
                </button>
              </li>
            ))}
          </ul>
          <p className="hidden p-4 font-mono text-sm text-mist/70 @2xl:pointer-fine:block">
            ← → switch
          </p>
        </nav>

        <article
          ref={page}
          tabIndex={-1}
          className="min-h-0 min-w-0 flex-1 touch-pan-y overflow-y-auto overscroll-contain p-4 @2xl:p-6"
          onPointerDown={({ clientX: x, clientY: y }) => {
            swipe.current = { x, y };
          }}
          onPointerUp={({ clientX, clientY, pointerType }) => {
            const x = clientX - swipe.current.x;
            const y = clientY - swipe.current.y;
            if (pointerType === "mouse" || Math.abs(x) < SWIPE) return;
            if (Math.abs(x) > Math.abs(y) * 2) step(index, x < 0 ? 1 : -1);
          }}
        >
          {project ? (
            <ProjectView key={project.id} {...project} />
          ) : (
            <p>Projects are on their way.</p>
          )}
        </article>
      </div>

      {/* Light on the glass. The screen outline comes from the camera. */}
      <span
        aria-hidden="true"
        className="pointer-events-none absolute inset-0 bg-linear-115 from-white/6 via-transparent via-35% to-transparent"
      />
    </Panel>
  );
}
