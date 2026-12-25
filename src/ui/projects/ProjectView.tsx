import { useState } from "react";
import type { Project } from "../../content/projects.ts";
import { Icon } from "../Icon.tsx";

function Gallery({ images }: Pick<Project, "images">) {
  const [index, setIndex] = useState(0);
  const [broken, setBroken] = useState<string[]>([]);
  const working = images.filter(({ src }) => !broken.includes(src));
  const image = working[index % working.length];
  if (!image) return null;

  const position = working.indexOf(image);
  const turn = (by: number) =>
    setIndex((position + by + working.length) % working.length);
  const arrow =
    "grid size-11 cursor-pointer place-items-center rounded-full transition-colors hover:bg-mist/15";
  return (
    <figure className="max-@3xl:order-first">
      <img
        src={import.meta.env.BASE_URL + image.src}
        alt={image.alt}
        width={1600}
        height={900}
        onError={() => setBroken((sources) => [...sources, image.src])}
        className="aspect-video h-auto w-full rounded-lg bg-raised object-cover"
      />
      {working.length > 1 && (
        <figcaption className="flex items-center justify-center gap-2 font-mono text-sm">
          <button
            type="button"
            aria-label="Previous image"
            onClick={() => turn(-1)}
            className={arrow}
          >
            <Icon name="previous" />
          </button>
          <span aria-live="polite" className="tabular-nums">
            {position + 1}/{working.length}
          </span>
          <button
            type="button"
            aria-label="Next image"
            onClick={() => turn(1)}
            className={arrow}
          >
            <Icon name="next" />
          </button>
        </figcaption>
      )}
    </figure>
  );
}

function ProjectLink({ href, label }: { href?: string; label: string }) {
  if (!href) return null;
  return (
    <a
      href={href}
      target="_blank"
      rel="noreferrer"
      className="flex min-h-11 items-center gap-2 rounded-full border border-sky/60 px-4 text-sky transition-colors hover:bg-sky/15"
    >
      {label}
      <Icon name="external" />
      <span className="sr-only">(opens in a new tab)</span>
    </a>
  );
}

export function ProjectView(project: Project) {
  const { title, pitch, role, year, tech, images, highlights } = project;
  return (
    <div className="@container animate-appear motion-reduce:animate-none">
      <div className="grid gap-x-8 gap-y-4 wrap-break-word @3xl:grid-cols-2">
        <header className="flex flex-col gap-1 @3xl:col-span-2">
          <h2 className="text-2xl font-semibold text-balance">{title}</h2>
          <p className="text-pretty text-mist/90">{pitch}</p>
          <p className="font-mono text-sm text-mist/70">
            {role} · {year}
          </p>
        </header>
        <Gallery images={images} />
        <div className="flex min-w-0 flex-col gap-4">
          <ul className="flex flex-wrap gap-2" aria-label="Built with">
            {tech.map((name) => (
              <li
                key={name}
                className="rounded-full bg-raised px-3 py-1 font-mono text-sm"
              >
                {name}
              </li>
            ))}
          </ul>
          <ul
            className="flex list-disc flex-col gap-2 pl-5 marker:text-gold"
            aria-label="Highlights"
          >
            {highlights.map((highlight) => (
              <li key={highlight}>{highlight}</li>
            ))}
          </ul>
          <div className="flex flex-wrap gap-3">
            <ProjectLink href={project.demoUrl} label="Live Demo" />
            <ProjectLink href={project.githubUrl} label="GitHub" />
          </div>
        </div>
      </div>
    </div>
  );
}
