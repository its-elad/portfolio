import {
  useEffect,
  useRef,
  type CSSProperties,
  type PropsWithChildren,
} from "react";
import { useViewStore, type Section } from "../state/useViewStore.ts";

interface Props {
  section: Section;
  label: string;
  className: string;
  style?: CSSProperties;
}

/**
 * A page lined up with the monitor or book. Opening it moves focus to its
 * `[tabindex="-1"]` element, and closing it returns focus to the bar.
 */
export function Panel({
  section,
  label,
  className,
  style,
  children,
}: PropsWithChildren<Props>) {
  const isOpen = useViewStore(
    (state) => state.view === "open" && state.section === section,
  );
  const panel = useRef<HTMLElement>(null);

  useEffect(() => {
    if (isOpen)
      panel.current
        ?.querySelector<HTMLElement>('[tabindex="-1"]')
        ?.focus({ preventScroll: true });
    else if (panel.current?.contains(document.activeElement))
      document.getElementById(`open-${section}`)?.focus();
  }, [isOpen, section]);

  // Hidden pages stay in place, so their first image is ready early.
  const visibility = isOpen
    ? "visible opacity-100 transition-opacity duration-300"
    : "invisible opacity-0 transition-[opacity,visibility] duration-200";
  return (
    <section
      ref={panel}
      aria-label={label}
      className={`panel ${visibility} ${className}`}
      style={style}
    >
      {children}
    </section>
  );
}
