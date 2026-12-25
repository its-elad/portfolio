const paths = {
  morning: "M4 18h16M7 18a5 5 0 0 1 10 0M12 5v4M4.5 10.5l2 2M19.5 10.5l-2 2",
  midday:
    "M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.4 1.4M17.6 17.6 19 19M5 19l1.4-1.4M17.6 6.4 19 5",
  evening: "M4 18h16M7 18a5 5 0 0 1 10 0M12 4v5M9.5 7l2.5 2.5L14.5 7",
  night: "M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5",
  reset: "M4 4v5h5M4.5 9A8.5 8.5 0 1 1 3.5 13",
  close: "M6 6l12 12M18 6 6 18",
  previous: "M15 5l-7 7 7 7",
  next: "M9 5l7 7-7 7",
  external: "M8 6h10v10M18 6 6 18",
};

export function Icon({ name }: { name: keyof typeof paths }) {
  return (
    <svg
      aria-hidden="true"
      viewBox="0 0 24 24"
      className="size-5 shrink-0 fill-none stroke-current stroke-2"
      strokeLinecap="round"
      strokeLinejoin="round"
    >
      <path d={paths[name]} />
    </svg>
  );
}
