"""Check a prop, export its GLB, then render its contact sheet."""

from pathlib import Path

import bpy

import checks
import contact_sheet

OUTPUT = Path(__file__).parents[1] / "output"


def finish(root, **expected):
    """End every prop script with this. `expected` goes to checks.run."""
    checks.run(root, **expected)
    OUTPUT.mkdir(exist_ok=True)

    bpy.ops.object.select_all(action="DESELECT")
    for o in (root, *root.children_recursive):
        o.select_set(True)
    glb = OUTPUT / f"{root.name}.glb"
    bpy.ops.export_scene.gltf(
        filepath=str(glb),
        export_format="GLB",
        use_selection=True,
        export_yup=True,
        export_image_format="NONE",  # the website adds the images
        export_animations=False,
        export_cameras=False,
        export_lights=False,
    )
    print(f"EXPORT {glb}")
    contact_sheet.render(root, OUTPUT / f"{root.name}.png")
