import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from math import cos, pi, sin

from voxel_lib import new_scene
from voxels import Voxels, finish_voxels

new_scene()
rocket = Voxels(0.006)
AXIS = (0, 21)


def tube(start, stop, radius, color, end=None, inner=0):
    """`start` and `stop` count from the engines; the nose points left (-x)."""
    for u in range(start, stop):
        r = radius if end is None else radius + (end - radius) * (u - start) / max(stop - start - 1, 1)
        rocket.round("x", AXIS, -u, -u + 1, r, color, inner=inner)


def around(y, z):
    """Which of eight sectors a cell is in."""
    from math import atan2
    return int((atan2(z + 0.5 - AXIS[1], y + 0.5) / (2 * pi) * 8 + 8.5) % 8)


def ribbed(x, y, z):
    return "rocket_shade" if (y + z) % 3 == 0 else "rocket_white"


RIBS = lambda x, y, z: "cart_gray_1" if x % 2 else "rocket_white"
CHECK = lambda x, y, z: "eye_black" if around(y, z) % 2 else "rocket_white"
CHECK_B = lambda x, y, z: "rocket_white" if around(y, z) % 2 else "eye_black"

# Five engine bells behind a dark thrust frame.
for y, z in ((0, 0), (-6, -6), (6, -6), (-6, 6), (6, 6)):
    at = (AXIS[0] + y, AXIS[1] + z)
    for step in range(12):
        color = "gear_2" if step in (2, 3, 7) else "base_black_2"
        rocket.round("x", at, -step, 1 - step, 4.4 - step * 0.16 - (step > 7) * 0.7, color,
                     inner=3.2 if step < 4 else 0)
    rocket.round("x", at, -5, -4, 2.4, "clay_1")
tube(10, 13, 10, "gear_1")
tube(12, 16, 11, "rocket_white")
tube(16, 28, 11, CHECK)
tube(28, 37, 11.2, RIBS)
tube(37, 60, 11, ribbed)
tube(58, 68, 11.05, CHECK)
tube(68, 77, 11.05, CHECK_B)
tube(77, 97, 11, ribbed)
tube(96, 103, 11.2, RIBS)
tube(103, 112, 11, CHECK, end=7.4)
tube(112, 124, 7.2, ribbed)
tube(117, 119, 7.5, "key_blue")
tube(119, 124, 7.2, ribbed)
tube(124, 129, 7.4, "eye_black")
tube(129, 143, 7.0, ribbed, end=4.2)
tube(136, 137, 6.2, "cart_gray_1")
tube(143, 151, 3.8, "cart_gray_1", end=2.8)
tube(145, 146, 4.4, "gear_1")
tube(151, 154, 1.9, "rocket_white")
tube(154, 167, 1.1, "rocket_white")

# Four swept fins between the outer engines.
for quarter in range(4):
    angle = pi / 4 + quarter * pi / 2
    for reach in range(10, 18):
        for u in range(13, 26 - (reach - 10)):
            y, z = AXIS[0] + cos(angle) * reach, AXIS[1] + sin(angle) * reach
            rocket.box(y0 := -u, y0 + 1, round(y) - 1, round(y) + 1, round(z) - 1, round(z) + 1,
                       "rocket_white" if reach < 16 else "rocket_shade")


def decal(rows, start, top, colors):
    """Paint both sides of the drum. Rows read toward the engines on the front."""
    for front in (True, False):
        for row, line in enumerate(rows):
            for column, letter in enumerate(line):
                if letter == ".":
                    continue
                x = -start + column if front else -start + len(line) - 1 - column
                z = top - row
                ys = [y for xx, y, zz in rocket.cells if xx == x and zz == z]
                rocket.put(x, min(ys) if front else max(ys), z, colors[letter])


FLAG = ("BBBRRRR", "BBBWWWW", "BBBRRRR", "WWWWWWW", "RRRRRRR")
decal(FLAG, 53, 25, {"B": "blue", "R": "red", "W": "white"})
decal(("R.R.RRR.R.R.RR.R", "R.R.R.R.RRR.RRRR", "RRR.R.R.R.R.R.RR"), 94, 22, {"R": "red"})
decal(("WWWWWWWWW", "WRR.RR.RW", "WR..R.R.W", "WWWWWWWWW"), 26, 23, {"R": "red", "W": "rocket_white", ".": "red"})

# Two stands: a cradle on splayed legs.
for u in (34, 93):
    rocket.box(-u - 6, -u + 6, -10, 10, 0, 2, "gear_2")
    for x in (-u - 6, -u + 3):
        rocket.box(x, x + 3, -8, 8, 2, 8, "gear_2")
    rocket.box(-u - 5, -u + 5, -9, 9, 7, 9, "gear_1")
    for y in (-10, 6):
        rocket.box(-u - 4, -u + 4, y, y + 4, 8, 13, "gear_1")
    for x in range(-u - 4, -u + 4):
        for y in range(-7, 7):
            low = min((z for z in range(9, 22) if (x, y, z) in rocket.cells), default=9)
            rocket.box(x, x + 1, y, y + 1, 9, low, "gear_1")
finish_voxels("lego_saturn_v", rocket, (1.002, 0.156, 0.204), 14000)
