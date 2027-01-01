import type { PropsWithChildren } from "react";
import { timeOfDay } from "../../config/timeOfDay.ts";
import { profile } from "../../content/profile.ts";
import { useTimeStore } from "../../state/useTimeStore.ts";
import { CloseButton } from "../CloseButton.tsx";
import { Panel } from "../Panel.tsx";
import { CopyEmail } from "./CopyEmail.tsx";
import { inkLink } from "./inkLink.ts";

function Heading({ children }: PropsWithChildren) {
  return (
    <h3 className="mt-6 mb-2 text-xl font-semibold first:mt-0">{children}</h3>
  );
}

function InkLink({
  href,
  label,
  note = "opens in a new tab",
}: {
  href: string;
  label: string;
  note?: string;
}) {
  return (
    <a href={href} target="_blank" rel="noreferrer" className={inkLink}>
      {label}
      <span className="sr-only"> ({note})</span>
    </a>
  );
}

const page = "flex min-w-0 flex-col p-6 @3xl:px-10 @3xl:py-8";
const pageNumber =
  "mt-auto hidden pt-6 text-sm text-ink/70 spread:block" as const;

export function BookPages() {
  const phase = useTimeStore((state) => state.phase);
  const { name, title, bio, availability, stack, links, resumePath } = profile;
  return (
    <Panel
      section="about"
      label="About Me"
      style={{ backgroundColor: timeOfDay[phase].paper }}
      className="@container overflow-hidden font-serif text-ink"
    >
      <div
        tabIndex={-1}
        className="h-full overflow-y-auto overscroll-contain wrap-break-word"
      >
        <div className="relative grid min-h-full leading-relaxed spread:grid-cols-2">
          <div className={page}>
            <h2 className="pr-10 text-3xl font-semibold">{name}</h2>
            <p className="mb-5 text-lg text-[#7A4520] italic">{title}</p>
            <div className="flex flex-col gap-3">
              {bio.map((paragraph) => (
                <p key={paragraph}>{paragraph}</p>
              ))}
            </div>
            {availability && (
              <>
                <Heading>Availability</Heading>
                <p>{availability}</p>
              </>
            )}
            <p aria-hidden="true" className={`${pageNumber} text-right`}>
              1
            </p>
          </div>

          <div className={`${page} pt-0 spread:pt-6`}>
            <Heading>What I Work With</Heading>
            <dl className="grid grid-cols-[auto_1fr] gap-x-5 gap-y-2">
              {stack.map(({ group, items }) => (
                <div key={group} className="contents">
                  <dt className="font-semibold">{group}</dt>
                  <dd>{items.join(", ")}</dd>
                </div>
              ))}
            </dl>
            <Heading>Find Me</Heading>
            <ul className="flex flex-wrap gap-x-6">
              {links.github && (
                <li>
                  <InkLink href={links.github} label="GitHub" />
                </li>
              )}
              {links.linkedin && (
                <li>
                  <InkLink href={links.linkedin} label="LinkedIn" />
                </li>
              )}
              {links.email && (
                <li>
                  <CopyEmail email={links.email} />
                </li>
              )}
              {resumePath && (
                <li>
                  <InkLink
                    href={import.meta.env.BASE_URL + resumePath}
                    label="Resume"
                    note="PDF, opens in a new tab"
                  />
                </li>
              )}
            </ul>
            <p aria-hidden="true" className={pageNumber}>
              2
            </p>
          </div>

          {/* The shadow where the pages meet. */}
          <span
            aria-hidden="true"
            className="pointer-events-none absolute inset-0 hidden bg-[linear-gradient(90deg,transparent_44%,#2E262014_48%,#2E262040_50%,#2E262014_52%,transparent_56%)] spread:block"
          />
        </div>
      </div>
      <span
        aria-hidden="true"
        className="paper-grain pointer-events-none absolute inset-0 opacity-15 mix-blend-multiply"
      />
      <CloseButton className="absolute top-2 right-2 hover:bg-ink/10" />
    </Panel>
  );
}
