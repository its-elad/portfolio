import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from math import atan2, hypot, pi

from export import finish
from voxel_lib import Part, new_scene
from voxels import Voxels

new_scene()
CELL = 0.006
RADIUS, LOW, HIGH = 20, 3, 53
WOOD = {"caramel_dark": "M_wood", "caramel_deep": "M_wood", "cap_dark": "M_wood"}

# Shade: paper bulges between the hoops, which show as thin ribs.
shade = Voxels(CELL)
for z in range(LOW, HIGH):
    edge = min(z - LOW, HIGH - 1 - z)
    rib = (z - LOW) % 4 == 3
    radius = RADIUS - (4 if edge < 1 else 2 if edge < 3 else 1 if edge < 5 else 0) - rib * 0.7
    shade.round("z", (0, 0), z, z + 1, radius, "lantern_rib" if rib else "lantern_paper")
shade.round("z", (0, 0), 0, LOW, 14, "cap_dark")
shade.round("z", (0, 0), LOW, LOW + 1, 16, "cap_dark")
shade.round("z", (0, 0), HIGH, HIGH + 2, 15, "cap_dark")
shade.round("z", (0, 0), HIGH + 2, HIGH + 4, 11, "cap_dark", inner=8)
shade.box(-11, 11, -1, 1, HIGH + 3, HIGH + 5, "cap_dark")
shade.box(-1, 1, -1, 1, HIGH + 5, HIGH + 15, "cap_dark")
# Three gold triangles, wrapped around the side that faces the camera.
SIDE = 9
for x, y, z in list(shade.cells):
    if hypot(x + 0.5, y + 0.5) < RADIUS - 2 or not LOW + 5 < z < HIGH - 5:
        continue
    turn = (atan2(y + 0.5, x + 0.5) + pi / 4 + pi) % (2 * pi) - pi
    across, up = turn * RADIUS, z - 18
    row = up // SIDE
    if 0 <= row < 2:
        half = (SIDE - up % SIDE) * 0.56
        for middle in ((-SIDE * 0.58, SIDE * 0.58) if row == 0 else (0,)):
            if abs(across - middle) < half:
                shade.put(x, y, z, "triforce")

# Bracket: a wall plate, a thick arm and a stepped brace.
arm = Voxels(CELL)
arm.box(-33, -29, -7, 7, 56, 78, "caramel_dark")
arm.box(-29, 5, -4, 4, 70, 76, "caramel_dark")
arm.box(-29, 5, -4, 4, 69, 70, "caramel_deep")
for step in range(3):
    arm.box(-29, -20 + step * 3, -3, 3, 60 + step * 3, 63 + step * 3, "caramel_deep")
arm.box(-3, 3, -3, 3, 67, 70, "cap_dark")

shift = (6.5 * CELL, 0, 0)
hinge = (6.5 * CELL, 0, 68 * CELL)
root = Part("lantern").build()
bracket = Part("bracket", parent=root)
arm.emit(bracket, shift, "M_wood", floor_hidden=False)
bracket.build()
body = Part("body", origin=hinge, parent=root)
shade.emit(body, shift, "M_lantern", WOOD, floor_hidden=False)
body.build()
finish(root, size=(0.318, 0.240, 0.468), max_triangles=6000,
       parts={"bracket": (0, 0, 0), "body": hinge})
