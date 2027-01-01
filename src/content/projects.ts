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

export const projects: Project[] = [
  {
    id: "sql-lineage",
    title: "SQL Lineage",
    pitch:
      "A TypeScript library for full column-level lineage in Trino SQL: it shows exactly which source columns each result column comes from.",
    role: "Solo project",
    year: "2026",
    tech: ["TypeScript", "ANTLR4", "Trino", "React", "Turborepo"],
    images: [
      {
        src: "projects/sql-lineage-graph.png",
        alt: "Column-level lineage graph linking source tables and columns to query outputs",
      },
      {
        src: "projects/sql-lineage-editor.png",
        alt: "SQL Lineage Explorer showing a Trino query, table metadata and column-level lineage output",
      },
    ],
    highlights: [
      "Full column-level lineage: follows every output column to its source columns through expressions, CTEs, subqueries and set operations, in an OpenLineage-compatible format.",
      "Also tracks the columns that shape the result without appearing in it, such as those in filters, joins and grouping.",
      "Parses queries with Trino's official grammar, with no database connection, and reports any column it can't resolve.",
      "Includes a live demo that draws the lineage as an interactive graph.",
    ],
    demoUrl: "https://its-elad.github.io/sql-lineage/",
    githubUrl: "https://github.com/its-elad/sql-lineage",
  },
  {
    id: "openfga-types-gen",
    title: "OpenFGA Types Generator",
    pitch:
      "Turn an OpenFGA authorization model into model-specific TypeScript types, catching invalid relationship tuples before they reach your authorization system.",
    role: "Solo project",
    year: "2025-2026",
    tech: ["TypeScript", "Node.js", "OpenFGA"],
    images: [],
    highlights: [
      "Generates from local DSL, JSON or modular models, or fetches a model from a running OpenFGA server.",
      "Constrains tuple object types, relations and direct user shapes to match the model.",
      "Includes typed tuple builders and model metadata, and can parse the model into a traversable structure.",
      "Uses the TypeScript compiler API and works alongside the OpenFGA SDK.",
    ],
    githubUrl: "https://github.com/its-elad/openfga-types-gen",
  },
  {
    id: "portfolio",
    title: "This Portfolio",
    pitch: "An interactive 3D portfolio built with React Three Fiber.",
    role: "Solo project",
    year: "2026",
    tech: [
      "React",
      "TypeScript",
      "Three.js",
      "Tailwind CSS",
      "Python",
      "Blender",
    ],
    images: [],
    highlights: [
      "Combines an interactive 3D scene, animated camera transitions and deep links to individual projects.",
      "Builds and compresses custom voxel models through a scripted Blender and Python pipeline.",
      "Animates a day-night lighting cycle and renders on demand while panels are open.",
      "Supports reduced motion and falls back to a non-3D interface when WebGL is unavailable.",
    ],
    // TODO(content): add githubUrl once the repo is public
  },
];
