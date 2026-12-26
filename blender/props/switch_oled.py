import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from voxel_lib import Part, new_scene

new_scene()
root = Part("switch_oled").build()
console = Part("console", origin=(0, 0, 0.043), parent=root)
console.box((0.296, 0.026, 0.168), (0, 0, 0.032), "black", "M_gloss", bevel=0.005)
console.box((0.198, 0.003, 0.077), (0, 0.013, 0.042), "black", "M_gloss", bevel=0.001)
console.build()

parts = {"console": (0, 0, 0.043), "dock": (0, 0, 0)}
for side, sign, color in (("left", -1, "joycon_cyan"), ("right", 1, "joycon_coral")):
    x = sign * 0.177
    name = f"joycon_{side}"
    origin = (x, 0, 0.032)
    controller = Part(name, origin=origin, parent=root)
    controller.box((0.066, 0.035, 0.168), origin, color, bevel=0.012)
    controller.box((0.056, 0.020, 0.013), (x, 0.003, 0.177), "black",
                   bevel=0.004)
    stick = 0.148 if sign == -1 else 0.106
    buttons = 0.106 if sign == -1 else 0.148
    controller.box((0.027, 0.008, 0.027), (x, -0.020, stick - 0.0135),
                   "black", bevel=0.0038)
    for dx, dz in ((0, 0.012), (0.012, 0), (0, -0.012), (-0.012, 0)):
        controller.box((0.010, 0.004, 0.010), (x + dx, -0.019, buttons + dz - 0.005),
                       "black", bevel=0.002)
    controller.box((0.012, 0.003, 0.004), (x - sign * 0.014, -0.018, 0.176),
                   "black", bevel=0.0008)
    if sign == 1:
        controller.box((0.004, 0.003, 0.012), (x - 0.014, -0.018, 0.172),
                       "black", bevel=0.0008)
    controller.box((0.010, 0.004, 0.010), (x - sign * 0.013, -0.018, 0.068),
                   "black", bevel=0.002)
    controller.build()
    parts[name] = origin

dock = Part("dock", parent=root)
dock.box((0.288, 0.12, 0.014), (0, 0, 0), "black", "M_dock", bevel=0.006,
         sides={"bottom": None})
dock.box((0.296, 0.035, 0.187), (0, -0.029, 0.007), "black", "M_dock",
         bevel=0.009)
dock.box((0.288, 0.042, 0.103), (0, 0.031, 0.007), "black", "M_dock",
         bevel=0.009)
dock.box((0.009, 0.002, 0.004), (-0.117, -0.047, 0.025), "leaf_light",
         bevel=0.001)
dock.build()
finish(root, size=(0.42, 0.12, 0.20), max_triangles=7000, parts=parts)
