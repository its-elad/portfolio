import { projects } from "../content/projects.ts";
import {
  targetSection,
  useViewStore,
  type Section,
} from "../state/useViewStore.ts";

interface Link {
  section: Section;
  projectId?: string;
}

/** Null means the room, which is also where unknown links lead. */
export function parseHash(hash: string): Link | null {
  if (hash === "#about") return { section: "about" };
  if (hash === "#note") return { section: "note" };
  if (hash === "#projects") return { section: "projects" };
  const project = projects.find(({ id }) => hash === `#projects/${id}`);
  return project ? { section: "projects", projectId: project.id } : null;
}

type View = Parameters<typeof targetSection>[0] & { projectId: string | null };

export function hashFor(state: View) {
  const section = targetSection(state);
  if (!section) return "";
  return section === "projects" && state.projectId
    ? `#projects/${state.projectId}`
    : `#${section}`;
}

/** Keeps the address and the view in step, in both directions. */
export function connectLinks() {
  let following = false;

  const write = (method: "pushState" | "replaceState") => {
    const hash = hashFor(useViewStore.getState());
    if (hash !== location.hash)
      history[method](null, "", hash || location.pathname + location.search);
  };

  const follow = () => {
    const { openProjects, openAbout, openNote, goHome } = useViewStore.getState();
    const link = parseHash(location.hash);
    following = true;
    if (!link) goHome();
    else if (link.section === "about") openAbout();
    else if (link.section === "note") openNote();
    else openProjects(link.projectId);
    following = false;
    write("replaceState");
  };

  follow();
  const unsubscribe = useViewStore.subscribe((state, previous) => {
    if (following) return;
    // Back leaves Projects in one step, however many projects were viewed.
    const moved = targetSection(state) !== targetSection(previous);
    write(moved ? "pushState" : "replaceState");
  });
  window.addEventListener("popstate", follow);
  return () => {
    unsubscribe();
    window.removeEventListener("popstate", follow);
  };
}
