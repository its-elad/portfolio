# dev-portfolio

A portfolio site set in a small 3D Japanese study. The monitor opens the projects, a book opens the About page, and a desk note can be read up close. Built with React, Three.js (React Three Fiber), Zustand and Tailwind.

## Run it

Needs Node.js 24.

| Command | What it does |
|---|---|
| `npm install` | Install dependencies, once |
| `npm run dev` | Run the site on this computer |
| `npm run dev:lan` | Serve it over the local Wi-Fi network; open the printed Network URL on a phone |
| `npm run build` | Type check and build into `dist/` |
| `npm run preview:lan` | Preview the build on a phone to check loading |
| `npm run check` | Type check, lint and tests |
| `npm run size` | Compare the build with the size targets |

Add `?debug` to the address to see the frame rate, draw calls and triangles, and to try the white Switch dock.

## Deploy

In the repository settings, set Pages > Build and deployment > Source to **GitHub Actions**. Pushes to `main` then build and deploy the site.

## Edit it

| To change | Edit |
|---|---|
| Name, title, bio, tech stack, availability, links | [`src/content/profile.ts`](src/content/profile.ts) |
| Projects | [`src/content/projects.ts`](src/content/projects.ts), with screenshots in `public/projects/` |
| Desk note (one string per line) | [`src/content/note.ts`](src/content/note.ts) |
| Tab title and page description | [`src/content/site.ts`](src/content/site.ts) |
| Resume | Replace `public/resume.pdf` |
| Where things stand in the room | [`src/config/sceneObjects.ts`](src/config/sceneObjects.ts) |
| Light in the four phases of the day | [`src/config/lighting.ts`](src/config/lighting.ts) |
| Page and quick bar colors | [`src/config/timeOfDay.ts`](src/config/timeOfDay.ts) |

Text that is still a sample is marked `TODO(content)`. The resume and screenshots are placeholders too.

## Models

Each model is a Python script in `blender/props/` or `blender/room/`. The compressed results in `public/models/` are committed, so Blender is only needed to change them.

1. Put `BLENDER_PATH=<full path to blender.exe>` in `.env.local`.
2. Run `npm run prop -- <id>`, for example `npm run prop -- mug`.

What's left to do is in [`plan/README.md`](plan/README.md).



## Third-Party Intellectual Property

All third-party names, trademarks, logos, characters, designs, product names, and other intellectual property referenced in this project belong to their respective owners.

References to third-party intellectual property are provided for identification, descriptive, educational, or illustrative purposes only. This project is independent and is not affiliated with, sponsored by, or endorsed by any third-party rights holders unless explicitly stated otherwise.

No ownership of third-party intellectual property is claimed or implied.