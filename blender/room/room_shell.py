import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from voxel_lib import Part, new_scene

new_scene()
room = Part("room_shell")
room.box((3.7, 3.7, 0.115), (0, 0, -0.077), "slab_cream", bevel=0.004)
room.box((3.68, 3.68, 0.123), (0, 0, 0.037), "soil", "M_subfloor", bevel=0.003)
room.box((3.64, 3.64, 0.036), (0, 0, 0.159), "tatami_binding", bevel=0.003)

# Mats between dark bands. u runs from the door wall, v from the shelf wall, both 0 to 1.
X0, X1, Y0, Y1 = -1.70, 1.80, 1.75, -1.80
EDGE, BAND, SEAM = 0.03, 0.032, 0.003


def mat(u0, u1, v0, v1, gaps):
    """`gaps` is the space to leave at the left, right, back and front, in meters."""
    left, right, back, front = gaps
    x0, x1 = X0 + (X1 - X0) * u0 + left, X0 + (X1 - X0) * u1 - right
    y0, y1 = Y0 + (Y1 - Y0) * v1 + front, Y0 + (Y1 - Y0) * v0 - back
    room.box((x1 - x0, y1 - y0, 0.009), ((x0 + x1) / 2, (y0 + y1) / 2, 0.191), "tatami_mat",
             "M_tatami", bevel=0.001, sides={"bottom": None})


mat(0, 0.31, 0, 0.73, (EDGE, BAND, EDGE, BAND))
mat(0.79, 1, 0, 0.73, (BAND, EDGE, EDGE, BAND))
mat(0.31, 0.79, 0, 0.25, (BAND, BAND, EDGE, BAND))
mat(0.31, 0.79, 0.25, 0.43, (BAND, BAND, BAND, BAND))
mat(0.31, 0.79, 0.43, 0.73, (BAND, BAND, BAND, BAND))
mat(0, 0.30, 0.73, 1, (EDGE, SEAM, BAND, EDGE))
mat(0.30, 0.60, 0.73, 1, (SEAM, SEAM, BAND, EDGE))
mat(0.60, 1, 0.73, 1, (SEAM, EDGE, BAND, EDGE))
room.box((3.7, 0.10, 2.5), (0, 1.80, 0.2), "plaster_cream", "M_plaster")
room.box((0.10, 3.51, 0.5), (-1.8, -0.005, 2.2), "plaster_cream", "M_plaster")
room.box((0.10, 0.090, 2.5), (-1.8, -1.805, 0.2), "plaster_cream", "M_plaster")
room.box((3.60, 0.04, 0.104), (0.05, 1.73, 2.56), "caramel", "M_wood")
room.box((0.04, 3.56, 0.104), (-1.73, -0.07, 2.56), "caramel", "M_wood")
room.box((3.52, 0.04, 0.09), (0.01, 1.73, 2.20), "caramel", "M_wood", bevel=0.003)
room.box((0.12, 3.48, 0.09), (-1.77, -0.03, 2.20), "caramel", "M_wood", bevel=0.003)
room.box((0.042, 0.042, 2.36), (-1.729, 1.729, 0.2), "caramel", "M_wood")
room.box((0.04, 0.085, 2.36), (-1.73, -1.8025, 0.2), "caramel", "M_wood")
room.box((0.085, 0.04, 2.36), (1.8075, 1.73, 0.2), "caramel", "M_wood")
room.box((3.45, 0.035, 0.045), (0, 1.733, 0.2), "caramel_dark", "M_wood")

# The sill carries both door tracks and continues outside the opening as a plank deck.
room.box((0.090, 3.5, 0.037), (-1.755, -0.03, 0.159), "caramel_light", "M_wood", bevel=0.001)
for x in (-1.80, -1.74):
    room.box((0.010, 3.496, 0.006), (x, -0.03, 0.194), "caramel_deep", "M_wood", bevel=0)
for i in range(4):
    room.box((0.082, 0.67, 0.036), (-1.843 - i * 0.086, -0.2325, 0.150), ("deck", "deck_dark")[i % 2],
             "M_wood", bevel=0.003)
room.box((0.33, 0.64, 0.05), (-1.965, -0.2325, 0.10), "caramel_dark", "M_wood", bevel=0.002)

# A cream cap runs along the top of both walls.
room.box((3.7, 0.10, 0.012), (0, 1.80, 2.70), "slab_cream", bevel=0.002)
room.box((0.10, 3.6, 0.012), (-1.8, -0.05, 2.70), "slab_cream", bevel=0.002)
finish(room.build(), size=(3.992, 3.7, 2.789), max_triangles=6000, bottom_center=False)
