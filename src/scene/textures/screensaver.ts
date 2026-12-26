import { CanvasTexture, SRGBColorSpace } from "three";

const PAUSE = 12; // ticks a finished line rests, with the cursor blinking
const ROW = 9;

export function makeScreensaver() {
  const canvas = document.createElement("canvas");
  canvas.width = 1024;
  canvas.height = 416;
  const ctx = canvas.getContext("2d");
  if (!ctx) throw new Error("Could not create the monitor screensaver.");

  const rect = (color: string, x: number, y: number, w: number, h: number) => {
    ctx.fillStyle = color;
    ctx.fillRect(x, y, w, h);
  };
  ctx.scale(2, 2);
  rect("#36353b", 0, 0, 512, 208);
  rect("#383940", 0, 0, 512, 13);
  rect("#292a30", 0, 13, 96, 187);
  rect("#282930", 437, 13, 75, 187);
  rect("#268fc6", 0, 200, 512, 8);
  const text = (value: string, x: number, y: number, color = "#c5c5cd") => {
    ctx.fillStyle = color;
    ctx.fillText(value, x, y);
  };
  ctx.font = "7.5px monospace";
  text("EXPLORER", 17, 24);
  text("room.ts    palette.ts    preview", 105, 9);
  text("OUTLINE", 446, 24);
  text("main   room.ts", 8, 206, "#ffffff");
  text("TypeScript    UTF-8    Ln 12", 395, 206, "#ffffff");
  const files = ["src", "scene", "camera.ts", "lighting.ts", "models.ts", "palette.ts", "room.ts",
    "textures", "controls.ts", "layout.test.ts", "package.json", "README.md"];
  for (const [row, file] of files.entries()) {
    const y = 35 + row * 9;
    const x = 12 + (row === 0 || row > 9 ? 0 : row === 1 || row === 7 ? 6 : 12);
    text(row > 1 && row < 10 ? "·" : "›", x, y, "#75b7d8");
    text(file, x + 8, y, row === 6 ? "#f0bc8a" : "#c5c5cd");
  }
  const lines = [
    "import { palette } from './palette';",
    "import { loadRoom } from './models';", "",
    "const room = await loadRoom();",
    "const daylight = palette.morning;", "",
    "export function lightRoom(value: number) {",
    "  const amount = Math.min(Math.max(value, 0), 1);",
    "  room.sun.color.copy(daylight.color);",
    "  room.sun.intensity = amount;", "}", "",
    "// Keep the room warm as the last daylight fades.",
    "export function resetRoom() {",
    "  lightRoom(1);",
    "  room.camera.reset();", "}",
  ];
  const colors = ["#e18caa", "#8dc5e5", "#ebc987", "#b4d39b"];
  for (const [i, name] of ["room", "daylight", "lightRoom", "resetRoom"].entries()) {
    text(name, 446, 36 + ROW * i);
  }

  // Two characters are typed per tick, then the line rests.
  const costs = lines.map((line) => Math.ceil(line.length / 2) + PAUSE);
  const cycle = costs.reduce((sum, cost) => sum + cost);
  const drawEditor = (tick: number) => {
    let rest = tick % cycle;
    let current = 0;
    while (rest >= costs[current]!) rest -= costs[current++]!;
    const bottom = Math.floor(tick / cycle) * lines.length + current;
    rect("#36353b", 96, 13, 341, 187);
    for (let row = 0; row < lines.length; row++) {
      const line = lines[(bottom + row + 1) % lines.length]!;
      const shown = row === lines.length - 1 ? line.slice(0, rest * 2) : line;
      const y = 25 + row * ROW;
      text(String(bottom - lines.length + row + 2), 102, y, "#9496a4");
      let x = 120;
      for (const [i, token] of shown.split(" ").entries()) {
        text(token, x, y, line.startsWith("//") ? "#8ea683" : colors[i % colors.length]);
        x += ctx.measureText(`${token} `).width;
      }
      const typing = rest * 2 < line.length;
      if (row === lines.length - 1 && (typing || Math.floor(tick / 5) % 2 === 0)) {
        rect("#f0f0f5", 120 + ctx.measureText(shown).width, y - 7, 1.5, 8.5);
      }
    }
  };
  const start = cycle - 1; // every line written, as the still picture
  let drawn = start;
  drawEditor(drawn);

  const texture = new CanvasTexture(canvas);
  texture.colorSpace = SRGBColorSpace;
  texture.flipY = false;
  return {
    texture,
    /** Redraws at most 10 times a second. */
    update(time: number) {
      const tick = start + Math.floor(time * 10);
      if (tick === drawn) return;
      drawn = tick;
      drawEditor(tick);
      texture.needsUpdate = true;
    },
  };
}
