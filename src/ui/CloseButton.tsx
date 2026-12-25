import { useViewStore } from "../state/useViewStore.ts";
import { Icon } from "./Icon.tsx";

export function CloseButton({ className }: { className: string }) {
  return (
    <button
      type="button"
      aria-label="Close"
      onClick={() => useViewStore.getState().goHome()}
      className={`grid size-11 shrink-0 cursor-pointer place-items-center rounded-full -outline-offset-4 transition-colors ${className}`}
    >
      <Icon name="close" />
    </button>
  );
}
