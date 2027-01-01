import { beforeEach, expect, test } from "vitest";
import { useViewStore } from "./useViewStore.ts";

const { openProjects, openAbout, openNote, goHome, arrived } = useViewStore.getState();
const now = () => {
  const { view, section } = useViewStore.getState();
  return section ? `${view} ${section}` : view;
};

beforeEach(() => {
  useViewStore.setState(useViewStore.getInitialState());
});

test("a section opens and closes", () => {
  arrived();
  openProjects();
  expect(now()).toBe("opening projects");
  arrived();
  expect(now()).toBe("open projects");
  goHome();
  expect(now()).toBe("closing projects");
  arrived();
  expect(now()).toBe("room");
});

test("switching section passes through the room", () => {
  arrived();
  openProjects();
  arrived();
  openAbout();
  expect(now()).toBe("closing projects");
  arrived();
  expect(now()).toBe("opening about");
});

test("the note can open, close and switch to another section", () => {
  arrived();
  openNote();
  arrived();
  expect(now()).toBe("open note");
  openAbout();
  expect(now()).toBe("closing note");
  arrived();
  expect(now()).toBe("opening about");
  goHome();
  arrived();
  expect(now()).toBe("room");
});

test("the latest request during a movement wins", () => {
  arrived();
  openProjects();
  openAbout();
  openProjects();
  expect(now()).toBe("opening projects");
  arrived();
  expect(now()).toBe("open projects");

  openAbout();
  goHome();
  arrived();
  expect(now()).toBe("room");
});

test("switching project stays in place", () => {
  arrived();
  openProjects("a");
  arrived();
  openProjects("b");
  expect(now()).toBe("open projects");
  openProjects();
  expect(useViewStore.getState().projectId).toBe("b");
});

test("a request while loading waits for the room", () => {
  openAbout();
  expect(now()).toBe("loading");
  arrived();
  expect(now()).toBe("opening about");
});
