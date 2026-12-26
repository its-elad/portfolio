import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from voxel_lib import Part, new_scene

new_scene()
root = Part("monitor").build()
body = Part("body", parent=root)
feet = [(-0.44, -0.108), (-0.35, -0.057), (-0.25, -0.019), (-0.13, 0.006),
        (0, 0.020), (0.13, 0.006), (0.25, -0.019), (0.35, -0.057), (0.44, -0.108)]
body.slab(feet + [(x, y + 0.046) for x, y in reversed(feet)], 0, 0.026,
          "black", bevel=0.004)
body.box((0.105, 0.092, 0.024), (0, 0.064, 0), "black", sides={"bottom": None})
body.box((0.084, 0.066, 0.190), (0, 0.042, 0.022), "charcoal", bevel=0.006)
body.box((0.131, 0.091, 0.165), (0, 0.012, 0.196), "black", bevel=0.009)


def front(x):
    return -0.070 - 0.040 * (x / 0.625) ** 2


xs = [i * 0.625 / 8 for i in range(-8, 9)]
body.slab([(x, front(x)) for x in xs] +
          [(x, front(x) + 0.055) for x in reversed(xs)],
          0.08, 0.54, "black", bevel=0.004)
for width, depth, bottom, height in ((1.08, 0.016, 0.106, 0.490),
                                   (0.89, 0.016, 0.132, 0.438),
                                   (0.64, 0.016, 0.163, 0.376)):
    profile = [(x * width / 1.25, front(x * width / 1.25) + 0.055) for x in xs]
    body.slab(profile + [(x, y + depth) for x, y in reversed(profile)],
              bottom, height, "charcoal" if width == 1.08 else "black", bevel=0.002)
body.box((0.007, 0.004, 0.003), (0.557, front(0.557) - 0.001, 0.097),
         "blue", bevel=0)
body.build()

screen = Part("screen", origin=(0, -0.072, 0.35), parent=root)
screen.materials.append("M_screen")
columns = []
for i in range(17):
    x = 1.2 * (i / 16 - 0.5)
    columns.append([screen.mesh.verts.new((x, front(x) - 0.002, z))
                    for z in (0.105, 0.595)])
for i, ((a, b), (c, d)) in enumerate(zip(columns, columns[1:])):
    face = screen.mesh.faces.new((a, c, d, b))
    for loop, uv in zip(face.loops, ((i / 16, 0), ((i + 1) / 16, 0),
                                     ((i + 1) / 16, 1), (i / 16, 1)), strict=True):
        loop[screen.uv].uv = uv
screen.build()
material = bpy.data.materials["M_screen"]
base = material.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
material.node_tree.links.remove(base.links[0])
base.default_value = (0.025, 0.035, 0.055, 1)
finish(root, size=(1.25, 0.22, 0.62), max_triangles=3000,
       parts={"body": (0, 0, 0), "screen": (0, -0.072, 0.35)})
