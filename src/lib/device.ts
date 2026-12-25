export const isTouch = () => matchMedia("(pointer: coarse)").matches;

export const prefersReducedMotion = () =>
  globalThis.matchMedia?.("(prefers-reduced-motion: reduce)").matches ?? false;

const parameters = new URLSearchParams(globalThis.location?.search);
export const isDebug = parameters.has("debug");

