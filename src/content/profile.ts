export interface Profile {
  name: string;
  title: string;
  /** One entry per paragraph. */
  bio: string[];
  availability: string;
  stack: { group: string; items: string[] }[];
  links: { github: string; linkedin: string; email: string };
  /** Path in public/. */
  resumePath: string;
}

// TODO(content): everything below is sample text
export const profile: Profile = {
  name: "Elad",
  title: "Fullstack Developer",
  bio: [
    "Sample biography. I build web products from the database to the last pixel, and I like the part in the middle where the two have to agree with each other.",
    "Most of my work is in TypeScript. I care about interfaces that explain themselves, services that fail politely, and code the next person can change without fear.",
    "Away from the keyboard you can find me reading, building small models, or looking after a slowly growing collection of plants.",
  ],
  availability:
    "Sample availability: open to fullstack roles, remote or hybrid.",
  stack: [
    {
      group: "Frontend",
      items: ["TypeScript", "React", "Three.js", "Tailwind CSS"],
    },
    { group: "Backend", items: ["Node.js", "Python", "REST", "GraphQL"] },
    { group: "Data", items: ["PostgreSQL", "Redis"] },
    { group: "Tools", items: ["Git", "Docker", "GitHub Actions", "Vitest"] },
  ],
  links: {
    github: "https://github.com/its-elad",
    linkedin: "https://www.linkedin.com/",
    email: "hello@example.com",
  },
  resumePath: "resume.pdf",
};
