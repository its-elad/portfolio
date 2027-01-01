import { existsSync } from "node:fs";
import { expect, test } from "vitest";
import { profile } from "./profile.ts";
import { projects } from "./projects.ts";

const isPublicFile = (path: string) => existsSync(`public/${path}`);

test("project ids are unique and work in a link", () => {
  const ids = projects.map(({ id }) => id);
  expect(new Set(ids).size).toBe(ids.length);
  for (const id of ids) expect(id).toMatch(/^[a-z0-9]+(-[a-z0-9]+)*$/);
});

test.each(projects)("$id is complete", (project) => {
  expect(project.highlights.length).toBeGreaterThanOrEqual(2);
  expect(project.highlights.length).toBeLessThanOrEqual(4);
  for (const { src, alt } of project.images) {
    expect(isPublicFile(src), src).toBe(true);
    expect(alt).not.toBe("");
  }
  for (const url of [project.demoUrl, project.githubUrl])
    if (url !== undefined) expect(url).toMatch(/^https:\/\//);
});

test("the profile's links work", () => {
  if (profile.resumePath) expect(isPublicFile(profile.resumePath)).toBe(true);
  if (profile.links.github) expect(profile.links.github).toMatch(/^https:\/\//);
  if (profile.links.linkedin)
    expect(profile.links.linkedin).toMatch(/^https:\/\//);
  if (profile.links.email) expect(profile.links.email).toMatch(/^\S+@\S+$/);
});
