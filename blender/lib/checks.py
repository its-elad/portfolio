"""Text check of a finished prop: size, names, origins, materials, triangles."""

import re

from mathutils import Vector

MATERIALS = {
    "M_matte",
    "M_gloss",
    "M_metal",
    "M_tatami",
    "M_wood",
    "M_plaster",
    "M_subfloor",
    "M_shoji_paper",
    "M_lantern",
    "M_screen",
    "M_book_paper",
    "M_leaf",
    "M_dock",
}
TOLERANCE = 0.001  # meters


def _close(a, b):
    return all(abs(x - y) <= TOLERANCE for x, y in zip(a, b, strict=True))


def _text(values):
    return " x ".join(f"{value:.3f}" for value in values)


def run(root, size, max_triangles, parts=None, bottom_center=True):
    """Print the results and raise if anything is wrong.

    `size` is width, depth, height. `parts` maps each moving part to its origin.
    Pass bottom_center=False for a prop whose origin is listed as something else.
    """
    expected = {root.name: (0, 0, 0), **(parts or {})}
    objects = [root, *root.children_recursive]
    meshes = [o for o in objects if o.type == "MESH"]
    nodes = {o.name: o for o in objects if o.type == "EMPTY"}
    problems = []

    corners = [o.matrix_world @ v.co for o in meshes for v in o.data.vertices]
    low = Vector(min(c[i] for c in corners) for i in range(3))
    high = Vector(max(c[i] for c in corners) for i in range(3))
    actual = high - low
    if not _close(actual, size):
        problems.append(f"size is {_text(actual)}, expected {_text(size)}")
    if bottom_center and not _close(((low.x + high.x) / 2, (low.y + high.y) / 2, low.z), (0, 0, 0)):
        problems.append(f"origin is not at the bottom center: low {_text(low)}, high {_text(high)}")

    if set(nodes) != set(expected):
        problems.append(f"nodes are {sorted(nodes)}, expected {sorted(expected)}")
    for name, origin in expected.items():
        if not re.fullmatch(r"[a-z0-9]+(_[a-z0-9]+)*", name):
            problems.append(f"{name} is not snake_case")
        if name in nodes and not _close(nodes[name].matrix_world.translation, origin):
            problems.append(f"{name} origin is {_text(nodes[name].matrix_world.translation)}")
    for o in objects:
        if not _close(o.scale, (1, 1, 1)) or not _close(o.rotation_euler, (0, 0, 0)):
            problems.append(f"{o.name} has unapplied scale or rotation")

    materials = {m.name for o in meshes for m in o.data.materials}
    for name in materials:
        if name not in MATERIALS and not name.startswith("M_decal_"):
            problems.append(f"unknown material {name}")

    triangles = sum(len(p.vertices) - 2 for o in meshes for p in o.data.polygons)

    print(f"CHECK {root.name}")
    print(f"  size       {_text(actual)} m (w x d x h)")
    print(f"  nodes      {', '.join(sorted(nodes))}")
    print(f"  materials  {', '.join(sorted(materials))}")
    print(f"  triangles  {triangles} (advisory target: {max_triangles})")
    if problems:
        raise ValueError(f"{root.name} failed its check:\n  - " + "\n  - ".join(problems))
    print("  passed")
