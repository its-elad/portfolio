export interface Project {
  /** Used in the link: #projects/my-app. Lowercase letters, digits and dashes. */
  id: string;
  title: string;
  pitch: string;
  role: string;
  year: string;
  tech: string[];
  /** `src` is a path in public/. */
  images: { src: string; alt: string }[];
  /** Two to four. */
  highlights: string[];
  demoUrl?: string;
  githubUrl?: string;
}

// TODO(content): three sample projects, with sample links and images
export const projects: Project[] = [
  {
    id: "project-one",
    title: "Project One",
    pitch:
      "Sample pitch: a shared planner that keeps small teams in step, even when half of them are offline.",
    role: "Fullstack developer",
    year: "2026",
    tech: ["React", "TypeScript", "Node.js", "PostgreSQL", "WebSockets"],
    images: [
      {
        src: "projects/project-one-1.svg",
        alt: "Placeholder for the overview screen",
      },
      {
        src: "projects/project-one-2.svg",
        alt: "Placeholder for the editor screen",
      },
      {
        src: "projects/project-one-3.svg",
        alt: "Placeholder for the settings screen",
      },
    ],
    highlights: [
      "Sample highlight: edits made offline merge without conflicts once the connection returns.",
      "Sample highlight: the heaviest page loads its first content in under a second.",
      "Sample highlight: releases go out automatically after every reviewed change.",
    ],
    demoUrl: "https://example.com/project-one",
    githubUrl: "https://github.com/its-elad",
  },
  {
    id: "project-two",
    title: "Project Two, with a Longer Name",
    pitch:
      "Sample pitch: a reporting service that turns messy spreadsheets into numbers people can trust.",
    role: "Backend developer",
    year: "2025",
    tech: ["Python", "PostgreSQL", "Redis", "Docker"],
    images: [
      {
        src: "projects/project-two-1.svg",
        alt: "Placeholder for the report screen",
      },
    ],
    highlights: [
      "Sample highlight: imports explain exactly which row is wrong, and why.",
      "Sample highlight: long reports run in the background and resume after a restart.",
    ],
    githubUrl: "https://github.com/its-elad",
  },
  {
    id: "project-three",
    title: "Project Three",
    pitch: "Sample pitch: a tiny tool without screenshots or a public demo.",
    role: "Solo project",
    year: "2024",
    tech: ["Go", "SQLite"],
    images: [],
    highlights: [
      "Sample highlight: one file to install, with nothing to configure.",
      "Sample highlight: covered by tests from the first commit.",
    ],
  },
];
