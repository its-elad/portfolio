# Copilot instructions

- End every answer with `Skills used: <names>`, or `Skills used: none` if no skill was loaded.

## Project

An interactive 3D Japanese study room that presents Elad's fullstack work. React, Three.js and Blender scripts, built as static files.

What's left to do is in [plan/README.md](../plan/README.md).

## Rules

- Don't commit or push without Elad's approval.
- Keep the exact package versions in `package.json`. Ask before adding, upgrading or replacing a package.
- Mark sample content with `TODO(content)`. Everything Elad edits lives in `src/content/`.
- When a decision changes what's left to do, update `plan/README.md`.
- For models, use the `blender-assets` skill. For code in `src/scene/`, use `scene-conventions`.

## Commands

| Command | Purpose |
|---|---|
| `npm run dev` | Run the site |
| `npm run check` | Type check, lint and tests |
| `npm run build` | Type check and production build |
| `npm run preview:lan` | Serve the build to a phone |
| `npm run prop -- mug` | Build, check and compress one model |
| `npm run size` | Report the build size against advisory targets |
