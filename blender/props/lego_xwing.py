import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxels import Voxels, finish_voxels, noise

new_scene()
ship = Voxels(0.004)
MID = 23
HULL = lambda x, y, z: "rocket_shade" if noise(x // 4, y // 4, z // 3) > 0.76 else "rocket_white"

# Stand: a stepped foot and a post.
ship.box(-10, 10, -2, 22, 0, 2, "gear_2")
ship.box(-8, 8, 0, 20, 2, 4, "gear_1")
ship.box(-3, 3, 6, 14, 4, MID - 7, "gear_1")
ship.box(-5, 5, 3, 17, MID - 9, MID - 7, "gear_2")

# Fuselage: a long nose that widens toward the cockpit.
for y in range(-52, 34):
    if y < -40:
        half_x, low, high = 3 + (y > -50) + (y > -46), 3, 1 + (y > -49) + (y > -45)
        color = "handheld_gray" if y % 4 else "gray"
    elif y < 0:
        t = (y + 40) / 40
        half_x, low, high, color = round(5 + 3 * t), round(4 + 3 * t), round(3 + 3 * t), HULL
    else:
        half_x, low, high, color = 9, 7, 7, HULL
    for z in range(-low, high):
        inset = 1 if z in (-low, high - 1) else 0
        ship.box(-half_x + inset, half_x - inset, y, y + 1, MID + z, MID + z + 1, color)
# Red stripes on both sides of the nose, broken by white gaps.
for y0, y1 in ((-38, -33), (-30, -13), (-10, -6)):
    for y in range(y0, y1):
        half = max(x for x, yy, z in ship.cells if yy == y and z == MID) + 1
        for x in (-half, half - 1):
            ship.box(x, x + 1, y, y + 1, MID - 2, MID + 1, "wing_red")
ship.box(-2, 2, -36, -22, MID + 3, MID + 5, HULL)
ship.box(-1, 1, -34, -28, MID + 5, MID + 6, "key_yellow")
# Cockpit canopy in a dark frame, then the astromech and the engine deck.
for step in range(6):
    ship.box(-5 + step // 3, 5 - step // 3, -16 + step * 2, 4, MID + 5 + step, MID + 6 + step,
             lambda x, y, z: "gear_2" if x in (-1, 0) or abs(x + 0.5) > 3.6 else "canopy")
ship.box(-6, 6, 4, 32, MID + 7, MID + 9, "gear_1")
ship.box(-4, 4, 12, 30, MID + 9, MID + 10, "gear_2")
ship.box(-2, 2, 6, 10, MID + 9, MID + 13, "white")
ship.box(-2, 2, 6, 7, MID + 10, MID + 12, "blue")
ship.box(-7, 7, 33, 34, MID - 5, MID + 6, "gear_1")
ship.box(-4, 4, 34, 35, MID - 3, MID + 4, "gear_2")
for side in (-1, 1):
    x = side * 9 - (side < 0)
    ship.box(x, x + 1, 8, 28, MID - 4, MID + 4, lambda x, y, z: ("stone_1", "rocket_shade", "stone_3")[y // 3 % 3])

for side in (-1, 1):
    for up in (-1, 1):
        # Wings open into an X in steps. The rear edge stays straight.
        for i in range(34):
            x = side * (9 + i) - (side < 0)
            z = round(MID + up * (4 + i * 0.42)) - 1
            front, back = 4 + i // 4, 27 - i // 9
            ship.box(x, x + 1, front, back, z, z + 2, HULL)
            if 19 <= i < 28:
                ship.box(x, x + 1, front + 2, back - 5, z, z + 2, "wing_red")
            if i in (8, 30):
                ship.box(x, x + 1, front, back, z, z + 2, "handheld_gray")
        # Engines: a ringed intake, a white drum and a stepped nozzle with a pink core.
        at = (side * 14, MID + up * 8)
        for y0, y1, radius, inner, color in (
            (-5, -2, 6.0, 4.0, "gear_1"), (-2, 0, 6.6, 0, "handheld_gray"), (0, 3, 6.0, 0, "gray"),
            (3, 16, 5.2, 0, HULL), (16, 18, 6.0, 0, "handheld_gray"), (18, 28, 4.4, 0, "gear_1"),
            (21, 22, 5.0, 0, "gear_2"), (25, 26, 5.0, 0, "gear_2"), (28, 36, 4.0, 2.6, "gray"),
            (28, 33, 2.6, 0, "lens_pink"),
        ):
            ship.round("y", at, y0, y1, radius, color, inner=inner)
        ship.round("y", at, -4, -2, 4.0, "gear_2")
        ship.round("y", at, -5, -3, 1.6, "handheld_gray")
        # Cannons at the wingtips: a drum, a long barrel and the flash disc.
        at = (side * 43, round(MID + up * 18))
        for y0, y1, radius, color in ((8, 28, 2.4, "handheld_gray"), (12, 14, 3.0, "gear_1"), (22, 24, 3.0, "gear_1"),
                                      (-16, 8, 1.2, "handheld_gray"), (-12, -10, 3.6, "handheld_gray"),
                                      (-2, 0, 2.0, "gray")):
            ship.round("y", at, y0, y1, radius, color)
finish_voxels("lego_xwing", ship, (0.376, 0.352, 0.180), 14000)
