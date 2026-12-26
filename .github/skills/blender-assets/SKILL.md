---
name: blender-assets
description: Building 3D props for this project with Python scripts in Blender - the voxel_lib shapes, palette colors, automatic checks, contact sheet and GLB export. Use when creating or changing anything in blender/, or when `npm run prop` fails.
---

# Blender assets

One script per model, in `blender/props/` or `blender/room/`. `npm run prop -- <id>` checks it, exports it, renders its contact sheet and compresses it to `public/models/<id>.glb`.

Sizes and parts of each model are in its script's `finish()` call, and positions are in `src/config/sceneObjects.ts`. The `size` there must match the exported model to within 5 mm; `npm run check` tests it, and its order is width, height, depth. Reference images are in `plan/latest_reference.jpeg` and `plan/model_references/`, a local folder that Git ignores; gather enough before modeling. If that folder doesn't exist or has no reference for the model, ask the developer for one. Shapes are blocky with small beveled edges, and no model has baked sunlight. Match the silhouette, detail and color first; triangle counts are diagnostic, not a reason to simplify a visible feature.

## Script

```python
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from voxel_lib import Part, new_scene

new_scene()

base = Part("example_box")
base.box((0.4, 0.3, 0.1), (0, 0, 0), "brown", sides={"bottom": None})
root = base.build()

lid = Part("example_lid", origin=(0, 0.15, 0.1), parent=root)
lid.box((0.4, 0.3, 0.02), (0, 0, 0.1), "red", "M_gloss")
lid.build()

finish(
    root,
    size=(0.4, 0.3, 0.12),
    max_triangles=200,
    parts={"example_lid": (0, 0.15, 0.1)},
)
```

- Build the parent before its children. The first part has the model's ID.
- `size` is width, depth, height. `parts` lists each moving part and its origin.
- `sides` recolors a side, or removes it with `None`. Remove sides that can never be seen.

## Coordinates

- Meters. `x` right, `y` back, `z` up. **The front faces `-y`**, which becomes website `+z`.
- Each shape is placed by its bottom center, in whole-prop coordinates, even inside a moving part.
- The model's origin is its bottom center. Pass `bottom_center=False` only for a model that needs another origin.

## Shapes

| Method | Notes |
|---|---|
| `box(size, at, color)` | |
| `cylinder(radius, height, at, color)` | 16 sides. Use 12, or 8 for small parts, through `segments` |
| `stud(at, color)` | LEGO stud. Visible top surfaces only |

`box` and `cylinder` also take `material`, `bevel` in meters (0 for none) and `sides`.

## Voxel models

Props that follow a brick-built reference are filled on a grid with `Voxels` from `blender/lib/voxels.py`, then merged into few large faces by `emit()`. `finish_voxels()` ends a model made of one grid. Pots, leaves and bonsai canopies are in `voxel_plants.py`.

## Colors and materials

- Colors are names from `blender/lib/palette.py`. **Add new ones at the end.** Reordering recolors every model exported before.
- Material names are the keys of `materials` in `src/scene/materials.ts`. The website supplies the real material, so a new one needs an entry there.

## Checking

1. Fix every line of the text check first. The export doesn't run until it passes.
2. Then view `blender/output/<id>.png` once: front, right, back, and from the website's camera angle.
3. After two failed visual attempts, stop and review the brief.

## Don't change

- Each named node is an empty with its mesh in a `_mesh` child. Compression moves and scales the node that holds the mesh, so without this, moving parts would turn around the wrong point.
