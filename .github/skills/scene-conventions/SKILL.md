---
name: scene-conventions
description: Rules for this project's Three.js room - coordinates, placing models, shared materials, state and performance baselines. Use when writing or changing code in src/scene/, src/config/ or src/state/.
---

# Scene conventions

## Coordinates

- 1 unit = 1 meter. The origin is the center of the floor.
- `x` toward the lower right, `y` up, `z` toward the lower left.
- Shoji wall at `x = -1.8`, shelf wall at `z = -1.8`. The other two sides are open.
- A model's front faces `+z`, and its origin is its bottom center.

## Models

- Every model is an entry in `src/config/sceneObjects.ts`, drawn by `Prop`. That file is the source of truth for positions.
- Start asset paths with `import.meta.env.BASE_URL`. The site must also work from a subfolder.
- `npm run check` tests every file in `public/models/`.
- Animate named nodes such as `cat_tail`, never their `_mesh` children. Compression changed those children's transforms.

## Materials

- Models carry material names only. `src/scene/materials.ts` holds one shared material for each name.
- Don't change a shared material to affect one object, because every other object using it changes too.
- Palette images need `flipY = false` and nearest filtering.

## State

- Zustand stores hold values the interface reacts to: view, open section, day phase.
- Values that change every frame stay in refs and are changed in `useFrame`. Never call a state setter there.

## Performance baselines

During the reference-matching pass, visual fidelity takes priority. FPS, draw calls, triangles, and download size are measurements, not acceptance gates.

| | Desktop | Phone |
|---|---|---|
| Frame rate | 60 fps | At least 30 fps |
| Draw calls | 150 | 150 |
| Triangles | 200,000 | 200,000 |
| Pixel density | Up to 2 | Up to 1.5 |

- One light casts shadows. The only screen-space pass is the ambient occlusion in `src/scene/lighting/AmbientOcclusion.tsx`. It multiplies onto the finished picture, so the monitor and book keep the exact colors of their HTML pages. Put glows and shadow-only shapes on its `NOT_SOLID` layer.
- `npm run size` reports the load size against the previous 5 MB target.
