import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from voxel_lib import Part, new_scene
from voxels import Voxels, patches

new_scene()
CELL = 0.0065
SHELL = "mug_1"


def corner(x, y, half):
    """Fluted corners: how far a cell is from the middle on both axes."""
    a, b = sorted((abs(x + 0.5), abs(y + 0.5)))
    return b < half and not (a > half - 2 and b > half - 2) and not (a > half - 4 and b > half - 1)


mug = Voxels(CELL)
for z in range(28):
    half = 10 if z < 2 else 11
    for x in range(-11, 11):
        for y in range(-11, 11):
            if corner(x, y, half) and (z < 23 or not corner(x, y, 9)):
                mug.put(x, y, z, SHELL)
# The ridge just above the foot.
for x in range(-11, 11):
    for y in range(-11, 11):
        if corner(x, y, 11) and not corner(x, y, 10):
            mug.put(x, y, 3, "mug_2")
mug.box(11, 16, -2, 2, 22, 25, SHELL)
mug.box(11, 16, -2, 2, 5, 8, SHELL)
mug.box(15, 19, -2, 2, 8, 22, SHELL)
mug.box(16, 18, -2, 2, 7, 23, SHELL)
mug.sprite((
    "MMMM...MM..",
    "..MMMM.MM..",
    "....MDDM...",
    "......DM...",
    ".OOOOOOD...",
    ".OooooOO..o",
    ".OooooOO..O",
    ".OOOOOOD...",
    "MMMMMMMM.MM",
    "MAMDAMMD...",
    "MMAMMADM...",
    "MDMMDMMD...",
), -6, 19, -11, {"M": "mug_maroon", "D": "leather_2", "O": "mug_olive", "o": "moss_2", "A": "clay_1"})

coffee = Voxels(CELL)
for x in range(-9, 9):
    for y in range(-9, 9):
        if corner(x, y, 9):
            coffee.put(x, y, 23, patches(("coffee_1", "coffee_1", "coffee_2"), 2))

offset = mug.middle()
root = Part("mug").build()
body = Part("mug_body", parent=root)
mug.emit(body, offset, "M_gloss")
body.build()
surface = (offset.x, offset.y, 23 * CELL)
drink = Part("coffee", origin=surface, parent=root)
coffee.emit(drink, offset, "M_gloss")
drink.build()
finish(root, size=(0.195, 0.143, 0.182), max_triangles=2500,
       parts={"mug_body": (0, 0, 0), "coffee": surface})
