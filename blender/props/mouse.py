import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from voxel_lib import Part, new_scene
from voxels import Voxels

new_scene()
CELL = 0.005


def notched(grid, half_x, half_y, z0, z1, color, cut=3):
    for x in range(-half_x, half_x):
        for y in range(-half_y, half_y):
            if half_x - abs(x + 0.5) + half_y - abs(y + 0.5) > cut:
                grid.box(x, x + 1, y, y + 1, z0, z1, color)


mat = Voxels(CELL)
notched(mat, 25, 26, 0, 1, "pad_edge")
notched(mat, 25, 26, 1, 2, "pad_edge")
notched(mat, 23, 24, 1, 2, "pad")

# The wheel end points at the monitor (+y); the back humps up under the palm.
mouse = Voxels(CELL)
for y in range(-18, 19):
    along = (y + 18) / 36
    half = 11 - (y < -15) - (y < -16) - (y < -12) - (y > 14) - (y > 17)
    top = 5 + round(7 * max(0, 1 - ((along - 0.40) / 0.56) ** 2) ** 0.75)
    for layer in range(top):
        inset = max(0, layer - top + 4) + (layer == 0)
        color = "mouse_1" if layer >= top - 1 else "mouse_2"
        if layer < 3:
            color = "mouse_3"
        mouse.box(-half + inset, half - inset, y, y + 1, 2 + layer, 3 + layer, color)
# Buttons, the split between them and the wheel.
mouse.paint(-12, 12, 1, 3, 5, 20, "mouse_3")
for y in range(3, 19):
    column = max(z for x, yy, z in mouse.cells if x == 0 and yy == y)
    mouse.box(-1, 1, y, y + 1, column, column + 1, "mouse_3")
    if 7 <= y < 14:
        mouse.box(-1, 1, y, y + 1, column, column + (2 if 8 <= y < 13 else 1), "silver")
mouse.paint(-12, -10, -8, 6, 5, 9, "mouse_3")
mouse.paint(10, 12, -8, 6, 5, 9, "mouse_3")

root = Part("mouse").build()
pad = Part("mouse_pad", parent=root)
mat.emit(pad)
pad.build()
body = Part("mouse_body", origin=(0, 0, 2 * CELL), parent=root)
mouse.emit(body)
body.build()
finish(root, size=(0.25, 0.26, 0.07), max_triangles=2000,
       parts={"mouse_pad": (0, 0, 0), "mouse_body": (0, 0, 2 * CELL)})
