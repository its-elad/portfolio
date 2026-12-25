import { useEffect, useState } from "react";
import { inkLink } from "./inkLink.ts";

export function CopyEmail({ email }: { email: string }) {
  const [result, setResult] = useState<"copied" | "blocked" | null>(null);

  useEffect(() => {
    if (result !== "copied") return;
    const timer = setTimeout(() => setResult(null), 2000);
    return () => clearTimeout(timer);
  }, [result]);

  const copy = async () => {
    try {
      // Missing on plain http, such as a phone on the local network.
      await navigator.clipboard.writeText(email);
      setResult("copied");
    } catch {
      setResult("blocked");
    }
  };

  return (
    <>
      <button type="button" onClick={copy} className={inkLink}>
        {result === "copied" ? "Copied" : "Copy email"}
      </button>
      <span role="status" className={result === "blocked" ? "" : "sr-only"}>
        {result === "copied" && "Email address copied"}
        {result === "blocked" && (
          <span className="ml-3 select-all">{email}</span>
        )}
      </span>
    </>
  );
}
