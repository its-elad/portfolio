import { expect, test } from "vitest";
import { projects } from "../../content/projects.ts";
import { nextProject } from "./projectNavigation.ts";

test("an empty project list has no next item", () => {
  expect(nextProject([], 0, 1)).toBeUndefined();
});

test("project navigation wraps around the list", () => {
  expect(nextProject(projects, 0, -1)).toBe(projects.at(-1));
  expect(nextProject(projects, projects.length - 1, 1)).toBe(projects[0]);
});
