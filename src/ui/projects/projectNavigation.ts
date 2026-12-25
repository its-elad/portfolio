import type { Project } from "../../content/projects.ts";

export function nextProject(
  projects: readonly Project[],
  from: number,
  by: number,
) {
  if (projects.length === 0) return undefined;
  return projects[(from + by + projects.length) % projects.length];
}
