export interface Profile {
  name: string;
  title: string;
  /** One entry per paragraph. */
  bio: string[];
  availability?: string;
  stack: { group: string; items: string[] }[];
  links: { github?: string; linkedin?: string; email?: string };
  /** Path in public/. */
  resumePath?: string;
}

// TODO(content): everything below is sample text
export const profile: Profile = {
  name: "Elad",
  title: "Fullstack Engineer",
  bio: [
    "I’ve spent 5+ years in software engineering, working across full-stack, DevOps, and data.",
    "I hold a BSc in Computer Science and enjoy building applications end to end",
    // keep the next line
    "Away from the keyboard you can find me reading, building small models, playing videogames, or planning my next trip to Japan.",
  ],
  availability: undefined,
  stack: [
    {
      group: "Frontend",
      items: ["TypeScript", "Next.js", "React", "CSS", "MUI"],
    },
    { group: "Backend", items: ["Python", "NestJS", "REST"] },
    {
      group: "Data",
      items: ["SQL", "Trino", "PostgreSQL", "Redis", "MongoDB"],
    },
    { group: "Tools", items: ["K8s", "Docker", "Git"] },
  ],
  links: {
    github: "https://github.com/its-elad",
    linkedin: undefined,
    email: undefined,
  },
  resumePath: undefined,
};
