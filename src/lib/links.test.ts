import { expect, test } from "vitest";
import { projects } from "../content/projects.ts";
import { hashFor, parseHash } from "./links.ts";

const { id } = projects[0]!;
const base = { section: null, next: null, projectId: null };

test("known links open their section, others the room", () => {
  expect(parseHash("#about")).toEqual({ section: "about" });
  expect(parseHash("#note")).toEqual({ section: "note" });
  expect(parseHash("#projects")).toEqual({ section: "projects" });
  expect(parseHash(`#projects/${id}`)).toEqual({
    section: "projects",
    projectId: id,
  });
  for (const hash of [
    "",
    "#nope",
    "#projects/",
    "#projects/nope",
    "#projects/%",
  ])
    expect(parseHash(hash)).toBeNull();
});

test("the address shows where the visitor is heading", () => {
  const projectId = id;
  expect(hashFor({ ...base, view: "room" })).toBe("");
  expect(hashFor({ ...base, view: "loading", next: "about" })).toBe("#about");
  expect(hashFor({ ...base, view: "opening", section: "note" })).toBe("#note");
  expect(
    hashFor({ ...base, view: "opening", section: "projects", projectId }),
  ).toBe(`#projects/${id}`);
  expect(hashFor({ ...base, view: "closing", section: "projects" })).toBe("");
  expect(
    hashFor({ view: "closing", section: "projects", next: "about", projectId }),
  ).toBe("#about");
});
