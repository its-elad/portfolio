import sys
from math import radians
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from voxel_lib import Part, new_scene

new_scene()
root = Part("gba").build()
body = Part("body", parent=root)
half = [(0, -0.100), (0.057, -0.098), (0.103, -0.088), (0.135, -0.075),
        (0.146, -0.064), (0.150, -0.049), (0.150, 0.063), (0.147, 0.074),
        (0.136, 0.083), (0.101, 0.090), (0.071, 0.100)]
outline = half + [(-x, y) for x, y in reversed(half[1:])]
body.slab(outline, 0.002, 0.033, "silver", "M_gloss", bevel=0.004)
body.slab([(x * 0.984, y * 0.984) for x, y in outline], 0.022, 0.021,
          "handheld_gray", "M_gloss", bevel=0.005)
bezel = [(-0.079, -0.057), (-0.069, -0.066), (-0.043, -0.072),
         (0, -0.074), (0.043, -0.072), (0.069, -0.066), (0.079, -0.057),
         (0.079, 0.062), (0.075, 0.072), (0.063, 0.077), (-0.063, 0.077),
         (-0.075, 0.072), (-0.079, 0.062)]
body.slab(bezel, 0.041, 0.005, "black", "M_gloss", bevel=0.002)
cross = [(-7, -20), (7, -20), (7, -7), (20, -7), (20, 7), (7, 7),
         (7, 20), (-7, 20), (-7, 7), (-20, 7), (-20, -7), (-7, -7)]
body.slab([(-0.111 + x / 1000, 0.020 + y / 1000) for x, y in cross],
          0.042, 0.008, "silver", "M_gloss", bevel=0.0015)
for x, y, color in ((0.100, 0.014, "key_yellow"), (0.125, 0.028, "joycon_coral")):
    body.cylinder(0.010, 0.007, (x, y, 0.043), color, "M_gloss", bevel=0.0015, segments=16)
for i in range(5):
    body.box((0.032, 0.002, 0.001), (0.111, -0.028 - 0.007 * i, 0.043),
             "gray", bevel=0, rotation=(0, 0, radians(14)))
for y in (-0.030, -0.048):
    body.cylinder(0.0048, 0.003, (-0.093, y, 0.043), "silver", bevel=0.001, segments=12)
body.cylinder(0.0028, 0.001, (0.104, 0.071, 0.043), "black", bevel=0, segments=8)
for sign in (-1, 1):
    body.box((0.047, 0.013, 0.016), (sign * 0.118, 0.084, 0.024), "silver",
             "M_gloss", bevel=0.002, rotation=(0, 0, radians(-sign * 14)))
for x, y, width, angle in ((-0.099, -0.086, 0.029, -16), (0.084, -0.092, 0.019, 12)):
    body.box((width, 0.003, 0.005), (x, y, 0.012), "black",
             bevel=0.001, rotation=(0, 0, radians(angle)))
body.box((0.151, 0.104, 0.005), (0, 0.021, 0), "handheld_gray", bevel=0.002)
body.box((0.025, 0.010, 0.006), (0, -0.028, 0.001), "warm_gray", bevel=0.001)
body.build()
screen = Part("screen", origin=(0, 0.006, 0.045), parent=root)
screen.box((0.130, 0.090, 0.003), (0, 0.006, 0.045), "handheld_lcd", "M_gloss", bevel=0.001)
screen.build()
finish(root, size=(0.30, 0.20, 0.05), max_triangles=5000,
       parts={"body": (0, 0, 0), "screen": (0, 0.006, 0.045)})
