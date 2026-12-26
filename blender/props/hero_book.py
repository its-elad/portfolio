import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from palette import uv
from voxel_lib import Part, new_scene

new_scene()
root = Part("hero_book").build()
hinge = (0, -0.09, 0.13)
spine = Part("spine", origin=hinge, parent=root)
spine.box((0.05, 0.007, 0.26), (0, -0.0875, 0), "red", bevel=0.001)
for z in (0.039, 0.053, 0.205, 0.219):
    spine.box((0.036, 0.0008, 0.003), (0, -0.0912, z), "yellow", bevel=0)
spine.build()


def leaf(part, sign):
    # Both one-sided faces start on the same pivot line, so they meet at every angle.
    verts = [part.mesh.verts.new((x, y, z)) for x, y, z in (
        (0, -0.09, 0.001), (sign * 0.0013, 0.089, 0.001),
        (sign * 0.0013, 0.089, 0.259), (0, -0.09, 0.259),
    )]
    face = part.mesh.faces.new(verts if sign == -1 else verts[::-1])
    face.material_index = len(part.materials)
    part.materials.append("M_book_paper")
    for loop in face.loops:
        loop[part.uv].uv = uv("white")


parts = {"spine": hinge}
for sign, side, cover_name in ((1, "left", "cover_back"), (-1, "right", "cover_front")):
    name = f"pages_{side}"
    pages = Part(name, origin=hinge, parent=root)
    pages.box((0.018, 0.176, 0.258), (sign * 0.011, 0.001, 0.001), "cream",
              bevel=0.001, sides={"back": "paper"})
    if side == "left":
        leaf(pages, sign)
    page_node = pages.build()
    cover = Part(cover_name, origin=hinge, parent=page_node)
    cover.box((0.0055, 0.176, 0.26), (sign * 0.02225, 0.002, 0), "red", bevel=0.001)
    cover.build()
    parts.update({name: hinge, cover_name: hinge})
    if side == "right":
        flip = Part("page_flip", origin=hinge, parent=page_node)
        leaf(flip, sign)
        flip.build()
        parts["page_flip"] = hinge

finish(root, size=(0.05, 0.182, 0.26), max_triangles=2500, parts=parts)
