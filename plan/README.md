# dev-portfolio: what's left

The site is built. Build steps 1 to 6 and the final review (step 8) are done. Remaining work: add portfolio content, publish when ready, or choose optional additions.

How to run and edit the site is in the [main README](../README.md). Design details such as positions, colors and timing live in the code.

![Room reference](./latest_reference.jpeg)

`latest_reference.jpeg` is the reference for the room, and `model_references/` holds the ones for the models.

## Portfolio content (step 7)

| Item | Where it goes |
|---|---|
| [x] Projects: title, pitch, role, year, tech, 2 to 4 highlights, demo and GitHub links | `src/content/projects.ts` |
| [x] SQL Lineage screenshots (16:9), with short descriptions. The other projects need none | `public/projects/`, `src/content/projects.ts` |
| [ ] Bio, professional title, tech stack and availability | `src/content/profile.ts` |
| [ ] GitHub, LinkedIn and email | `src/content/profile.ts` |
| [ ] Resume | `public/resume.pdf` |
| [ ] Tab title and page description | `src/content/site.ts` |

Before publishing a resume, remove any home address or phone number that should remain private.

**Done when**

- [ ] A search for `TODO(content)` finds nothing.
- [ ] Every link works. On a phone over plain `http`, Copy email shows the address instead of copying it, which is expected.
- [ ] The longest texts fit on desktop and phone.

## Publishing (not yet)

- Any static host works, such as GitHub Pages, Cloudflare Pages, Netlify or Vercel. `npm run build` puts the site in `dist/`, and it also works from a subfolder.
- Add a share image.
- Check loading on a phone over mobile data.
- Check the repo and resume for private details before making them public.
- Once the repo is public, add its `githubUrl` to the portfolio entry in `src/content/projects.ts`.
- The models are authorized voxel designs.

## Options

**Editable book titles.** Draw spine titles and colors from a `src/content/shelf.ts` file, so a book changes without Blender. Today the spines are part of the models.

**Change a look**

| What | Where |
|---|---|
| Retro game cases | `blender/props/retro_cases.py` |
| Shelf books | `blender/props/books_top.py`, `books_middle.py`, `manga_row.py` |
| Hero book | `blender/props/hero_book.py` |
| Lantern emblem | `blender/room/lantern.py` |

**Later versions**

- Mini-games on the Switch, 3DS or GBA.
- A sliding shoji door.
- An engineering blog.
- Sound.
- A guestbook or other backend features.

## Working rules

- React Three Fiber 9.8.2 needs React below 19.4, so don't upgrade React alone.
- Targets are advisory: 60 fps on desktop, at least 30 fps on a phone, and a build under 5 MB (`npm run size`).
