import { create } from "zustand";

export type Section = "projects" | "about" | "note";

interface ViewStore {
  view: "loading" | "room" | "opening" | "open" | "closing";
  /** The section being opened, shown or closed. */
  section: Section | null;
  /** The section to open once the camera is back in the room. */
  next: Section | null;
  /** The last project shown. Null until the visitor picks one. */
  projectId: string | null;
  hovered: Section | null;
  /** The section whose bar button has keyboard focus. */
  focused: Section | null;
  /** The visitor turned or zoomed the room away from its default view. */
  orbited: boolean;
  openProjects: (id?: string) => void;
  openAbout: () => void;
  openNote: () => void;
  goHome: () => void;
  /** Called by the camera when the current movement ends, or loading is done. */
  arrived: () => void;
}

/** Where the visitor is, or is heading. Null is the room. */
export function targetSection({
  view,
  section,
  next,
}: Pick<ViewStore, "view" | "section" | "next">) {
  return view === "loading" || view === "closing" ? next : section;
}

export const useViewStore = create<ViewStore>((set) => {
  const open = (wanted: Section) =>
    set(({ view, section }) => {
      if (view === "loading") return { next: wanted };
      if (view === "room" || section === wanted) {
        const settled = view === "open" && section === wanted;
        return {
          view: settled ? "open" : "opening",
          section: wanted,
          next: null,
          hovered: null,
        };
      }
      return { view: "closing", next: wanted };
    });

  return {
    view: "loading",
    section: null,
    next: null,
    projectId: null,
    hovered: null,
    focused: null,
    orbited: false,
    openProjects: (id) => {
      if (id) set({ projectId: id });
      open("projects");
    },
    openAbout: () => open("about"),
    openNote: () => open("note"),
    goHome: () =>
      set(({ view }) => ({
        view: view === "opening" || view === "open" ? "closing" : view,
        next: null,
        orbited: false,
      })),
    arrived: () =>
      set(({ view, next }) => {
        if (view === "opening") return { view: "open" };
        if (view !== "loading" && view !== "closing") return {};
        return next
          ? { view: "opening", section: next, next: null }
          : { view: "room", section: null };
      }),
  };
});
