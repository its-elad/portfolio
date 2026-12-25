// Build, check and compress one model: npm run prop -- mug
import { spawnSync } from "node:child_process";
import { existsSync, mkdirSync, statSync } from "node:fs";
import path from "node:path";

const root = path.resolve(import.meta.dirname, "..");
const envFile = path.join(root, ".env.local");
if (existsSync(envFile)) process.loadEnvFile(envFile);

function fail(message) {
  console.error(message);
  process.exit(1);
}

function run(command, args) {
  const { status, error } = spawnSync(command, args, {
    cwd: root,
    stdio: "inherit",
  });
  if (error) fail(`Could not run ${command}: ${error.message}`);
  if (status !== 0) fail(`Failed with exit code ${status}: ${command}`);
}

const id = process.argv[2];
if (!/^[a-z0-9_]+$/.test(id ?? "")) fail("Usage: npm run prop -- <prop_id>");

const script = ["props", "room"]
  .map((folder) => path.join(root, "blender", folder, `${id}.py`))
  .find((file) => existsSync(file));
if (!script) fail(`No ${id}.py in blender/props or blender/room.`);

const blender = process.env.BLENDER_PATH;
if (!blender || !existsSync(blender)) {
  fail("Set BLENDER_PATH in .env.local to the full path of blender.exe.");
}

run(blender, [
  "--background",
  "--factory-startup",
  "--python-exit-code",
  "1",
  "--python",
  script,
]);

const raw = path.join(root, "blender", "output", `${id}.glb`);
const compressed = path.join(root, "public", "models", `${id}.glb`);
mkdirSync(path.dirname(compressed), { recursive: true });
run(process.execPath, [
  path.join(root, "node_modules", "@gltf-transform", "cli", "bin", "cli.js"),
  "meshopt",
  raw,
  compressed,
]);

const kb = (file) => (statSync(file).size / 1000).toFixed(1);
console.log(`${id}: ${kb(raw)} KB raw, ${kb(compressed)} KB compressed`);
