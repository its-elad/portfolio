import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from voxel_lib import Part, new_scene

new_scene()
desk = Part("desk")
desk.box((2.2, 0.85, 0.039), (0, 0, 0.681), "furniture_oak", "M_wood", bevel=0.005)
desk.box((2.16, 0.812, 0.015), (0, 0, 0.666), "walnut", "M_wood", bevel=0.002)
for x in (-0.865, 0.865):
    desk.box((0.435, 0.780, 0.649), (x, 0.02, 0.017), "desk_oak", "M_wood", bevel=0.004)
    desk.box((0.404, 0.734, 0.03), (x, 0.019, 0), "walnut", "M_wood")
    desk.box((0.403, 0.011, 0.622), (x, -0.372, 0.031), "walnut", "M_wood")
    for z, height in ((0.043, 0.437), (0.491, 0.148)):
        desk.box((0.384, 0.021, height), (x, -0.3815, z), "furniture_oak", "M_wood", bevel=0.004)
        desk.box((0.14, 0.020, 0.031), (x, -0.401, z + height - 0.062),
                 "gray", "M_metal", bevel=0.006)
desk.box((1.31, 0.042, 0.28), (0, 0.325, 0.37), "oak", "M_wood")
finish(desk.build(), size=(2.2, 0.85, 0.72), max_triangles=3000)
