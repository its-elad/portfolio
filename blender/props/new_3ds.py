import sys
from math import radians
from pathlib import Path

from mathutils import Euler, Vector

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from voxel_lib import Part, new_scene

new_scene()
shell_width = 0.26
shell_length = 0.136
hinge = (0, 0.0275, 0.044)

root = Part("new_3ds").build()
base = Part("base", parent=root)
base.box((shell_width, shell_length, 0.038), (0, hinge[1] - shell_length / 2, 0), "white", "M_gloss",
         bevel=0.008, sides={"bottom": None})
base.box((0.251, 0.125, 0.010), (0, -0.043, 0.030), "white", "M_gloss",
         bevel=0.004)
for x, width in ((0, 0.18), (-0.11, 0.04), (0.11, 0.04)):
    base.box((width, 0.020, 0.020), (x, hinge[1], 0.032), "white", "M_gloss",
             bevel=0.006)
base.cylinder(0.016, 0.006, (-0.099, -0.021, 0.040), "silver", "M_gloss",
              bevel=0.002, segments=12)
for width, depth in ((0.028, 0.010), (0.010, 0.028)):
    base.box((width, depth, 0.003), (-0.099, -0.069, 0.040), "seat", "M_gloss",
             bevel=0.001, sides={"bottom": None})
base.cylinder(0.005, 0.004, (0.082, -0.009, 0.040), "silver", "M_gloss",
              bevel=0.001, segments=8)
for x, y, color in ((0.100, -0.023, "blue"), (0.114, -0.037, "red"),
                    (0.100, -0.051, "yellow"), (0.086, -0.037, "green")):
    base.cylinder(0.007, 0.004, (x, y, 0.040), color, "M_gloss", bevel=0.001, segments=12)
base.box((0.018, 0.006, 0.002), (0, -0.098, 0.040), "silver", "M_gloss", bevel=0.0008)
for x, width in ((-0.061, 0.032), (0.034, 0.087), (0.104, 0.018)):
    base.box((width, 0.002, 0.005), (x, -0.108, 0.013), "charcoal", bevel=0.0004)
for x in (-0.112, 0.112):
    base.box((0.022, 0.010, 0.008), (x, 0.024, 0.019), "silver", bevel=0.002)
base_node = base.build()
bottom_origin = (0, -0.043, 0.04)
bottom = Part("screen_bottom", origin=bottom_origin, parent=base_node)
bottom.box((0.136, 0.103, 0.002), bottom_origin, "black", "M_gloss", bevel=0.002)
bottom.box((0.128, 0.096, 0.001), (0, bottom_origin[1], 0.042), "lcd_off", "M_gloss",
           bevel=0, sides={"bottom": None})
bottom.build()

tilt = (-radians(35), 0, 0)
rotation = Euler(tilt).to_matrix()


def lid_box(part, size, center, color, bevel=0.002):
    x, y, z = Vector(hinge) + rotation @ Vector(center)
    part.box(size, (x, y, z - size[2] / 2), color, "M_gloss", bevel=bevel,
             rotation=tilt)


lid = Part("lid", origin=hinge, parent=root)
lid_box(lid, (shell_width, 0.016, shell_length), (0, 0, shell_length / 2), "white", bevel=0.006)
screen_center = 0.058
lid_box(lid, (0.168, 0.004, 0.104), (0, -0.008, screen_center), "black")
lid_box(lid, (0.011, 0.003, 0.011), (0, -0.008, 0.123), "black")
for sign in (-1, 1):
    for z in (0.069, 0.076, 0.083):
        lid_box(lid, (0.010, 0.003, 0.003), (sign * 0.105, -0.008, z), "silver",
                bevel=0)
lid_node = lid.build()
top_origin = tuple(Vector(hinge) + rotation @ Vector((0, -0.011, screen_center)))
top = Part("screen_top", origin=top_origin, parent=lid_node)
lid_box(top, (0.158, 0.002, 0.095), (0, -0.011, screen_center), "lcd_off", bevel=0)
top.build()
finish(root, size=(shell_width, 0.217, 0.157), max_triangles=5000,
       parts={"base": (0, 0, 0), "lid": hinge, "screen_top": top_origin,
              "screen_bottom": bottom_origin})
