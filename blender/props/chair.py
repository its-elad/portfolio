import sys
from math import cos, sin, tau
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from voxel_lib import Part, new_scene

new_scene()
root = Part("chair").build()
base = Part("chair_base", parent=root)
base.cylinder(0.047, 0.40, (0, 0, 0.04), "black", segments=12)
for x, y, w, d in ((0, 0, 0.62, 0.075), (0, 0, 0.075, 0.62)):
    base.box((w, d, 0.058), (x, y, 0.042), "seat")
for i in range(4):
    angle = tau * i / 4
    base.box((0.059, 0.059, 0.047), (0.267 * cos(angle), 0.267 * sin(angle), 0),
             "black", bevel=0.004)
base.build()
seat = Part("chair_seat", origin=(0, 0, 0.43), parent=root)
seat.box((0.51, 0.49, 0.06), (0, -0.018, 0.42), "seat", bevel=0.011)
seat.box((0.50, 0.48, 0.075), (0, -0.026, 0.47), "chair_taupe", bevel=0.015)
seat.box((0.37, 0.39, 0.018), (0, -0.051, 0.530), "chair_trim", bevel=0.007)
seat.box((0.456, 0.087, 0.57), (0, 0.263, 0.45), "seat", bevel=0.028)
for z in (0.538, 0.654, 0.770, 0.886):
    seat.box((0.314, 0.068, 0.113), (0, 0.229, z), "chair_taupe", bevel=0.008)
for sign in (-1, 1):
    seat.box((0.024, 0.014, 0.42), (sign * 0.125, 0.190, 0.570), "charcoal", bevel=0.003)
    for z, width in ((0.521, 0.060), (0.633, 0.070), (0.745, 0.076), (0.857, 0.070)):
        seat.box((width, 0.095, 0.111), (sign * 0.196, 0.231, z), "chair_taupe", bevel=0.008)
        seat.box((0.015, 0.015, 0.105), (sign * 0.201, 0.182, z + 0.003),
                 "chair_trim", bevel=0.003)
seat.box((0.32, 0.106, 0.133), (0, 0.25, 1.017), "chair_taupe", bevel=0.010)
seat.box((0.249, 0.030, 0.074), (0, 0.192, 1.039), "chair_trim", bevel=0.009)
for x in (-0.279, 0.279):
    seat.box((0.037, 0.045, 0.18), (x, 0.004, 0.49), "charcoal")
    seat.box((0.062, 0.31, 0.045), (x, -0.025, 0.645), "seat", bevel=0.006)
seat.build()
finish(root, size=(0.62, 0.62, 1.15), max_triangles=5000,
       parts={"chair_base": (0, 0, 0), "chair_seat": (0, 0, 0.43)})
