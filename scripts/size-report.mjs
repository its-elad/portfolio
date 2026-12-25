// Compare the production build with the advisory size targets: npm run size
import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import path from "node:path";
import { gzipSync } from "node:zlib";

const dist = path.resolve(import.meta.dirname, "..", "dist");
if (!existsSync(dist)) {
  console.error("Run npm run build first.");
  process.exit(1);
}

const TOTAL = 5000;
const parts = {
  "Code and styles": { limit: 450, bytes: 0 },
  Fonts: { limit: 150, bytes: 0 },
  Models: { limit: 2600, bytes: 0 },
  Images: { limit: 1200, bytes: 0 },
};

function partOf(file) {
  if (/\.(html|js|css)$/.test(file)) return "Code and styles";
  // Browsers fetch only the character sets a page uses, which is Latin here.
  if (/\.woff2$/.test(file)) return /-latin-(?!ext)/.test(file) && "Fonts";
  if (/\.glb$/.test(file)) return "Models";
  if (/\.(png|webp|jpe?g|svg)$/.test(file)) {
    return "Images";
  }
}

for (const file of readdirSync(dist, { recursive: true })) {
  const part = partOf(file);
  if (!part) continue;
  const full = path.join(dist, file);
  parts[part].bytes +=
    part === "Code and styles"
      ? gzipSync(readFileSync(full)).length
      : statSync(full).size;
}

let total = 0;
function report(name, kb, limit) {
  console.log(
    `${name.padEnd(16)}${kb.toFixed(1).padStart(8)} of ${limit} KB${kb > limit ? "  OVER" : ""}`,
  );
}
for (const [name, { limit, bytes }] of Object.entries(parts)) {
  total += bytes / 1000;
  report(name, bytes / 1000, limit);
}
report("Total", total, TOTAL);
