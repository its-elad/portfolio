import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from math import hypot

from voxel_lib import new_scene
from voxels import Voxels, finish_voxels, noise, patches

new_scene()
temple = Voxels(0.0046)
COBBLE = lambda x, y, z: ("cobble_1", "cobble_2", "cobble_2", "gear_1")[int(noise(x // 2, y // 2, 1) * 4)]
RED = lambda x, y, z: "temple_red_2" if noise(x // 3, y // 3, z // 4) > 0.8 else "temple_red"


def roof(cx, cy, half_x, half_y, z0, height, lift=4, ridge=True):
    """A hip roof that sweeps up: shallow at the eaves, steep at the top, corners raised."""
    deepest = min(half_x, half_y)
    along_x = half_x >= half_y
    for x in range(-half_x, half_x):
        for y in range(-half_y, half_y):
            dx, dy = half_x - abs(x + 0.5) - 0.5, half_y - abs(y + 0.5) - 0.5
            depth = min(dx, dy) / max(deepest - 1, 1)
            corner = max(0, 1 - hypot(dx, dy) / (deepest * 0.8))
            top = z0 + round(height * depth ** 1.5 + lift * corner ** 1.6)
            at_edge = min(dx, dy) < 1
            color = "roof_2" if at_edge or (top - z0) % 2 else "roof_1"
            temple.box(cx + x, cx + x + 1, cy + y, cy + y + 1, top - (1 if at_edge else 2), top + 1, color)
            if ridge and depth > 0.93 and (dx if along_x else dy) >= deepest - 2:
                temple.put(cx + x, cy + y, top + 1, "temple_gold")
    # Curled horns on the corners and at both ends of the ridge.
    for side in (-1, 1):
        for other in (-1, 1):
            x, y = cx + side * half_x - (side > 0), cy + other * half_y - (other > 0)
            for step in range(4):
                out = step // 2
                temple.box(x + side * out, x + side * out + 1, y + other * out, y + other * out + 1,
                           z0 + lift + step, z0 + lift + step + 2, "roof_2")
            temple.put(x - side, y - other, z0 + lift, "temple_gold")
        if ridge:
            reach = abs(half_x - half_y)
            x, y = (cx + side * reach, cy) if along_x else (cx, cy + side * reach)
            top = z0 + height
            for step in range(6):
                shift = side * (step // 2)
                temple.box(x + (shift if along_x else 0) - 1, x + (shift if along_x else 0) + 1,
                           y + (0 if along_x else shift) - 1, y + (0 if along_x else shift) + 1,
                           top + step, top + step + 2, "roof_2")


def wall(x0, x1, y0, y1, z0, z1, bays, along="x"):
    """White panels between red pillars, on a dark sill."""
    temple.box(x0, x1, y0, y1, z0, z1, "rocket_white")
    length = x1 - x0 if along == "x" else y1 - y0
    for i in range(bays + 1):
        at = round((x0 if along == "x" else y0) + (length - 3) * i / bays)
        if along == "x":
            temple.box(at, at + 3, y0 - 1, y1 + 1, z0, z1, RED)
        else:
            temple.box(x0 - 1, x1 + 1, at, at + 3, z0, z1, RED)
    if along == "x":
        temple.box(x0, x1, y0 - 1, y1 + 1, z1 - 2, z1, RED)
        temple.box(x0, x1, y0 - 1, y1 + 1, z0, z0 + 2, "temple_red_2")
    else:
        temple.box(x0 - 1, x1 + 1, y0, y1, z1 - 2, z1, RED)
        temple.box(x0 - 1, x1 + 1, y0, y1, z0, z0 + 2, "temple_red_2")


def emblem(cx, y, cz, face):
    """A round window: gold ring, white field, red mark."""
    for x in range(-5, 5):
        for z in range(-5, 5):
            distance = hypot(x + 0.5, z + 0.5)
            if distance < 4.8:
                temple.put(cx + x, y, cz + z, "temple_gold" if distance > 3.5 else
                           "temple_red" if distance < 1.6 or x in (-1, 0) and z % 2 else "rocket_white")


# Baseplate and the raised courtyard.
temple.box(-60, 60, -44, 44, 0, 3, "base_black")
temple.box(-58, 58, -42, 42, 3, 5, COBBLE)
temple.box(-38, 38, -24, 10, 5, 10, patches(("stone_1", "stone_2", "otter_cream_2"), 3))
for step in range(5):
    temple.box(-7, 7, -26 + step, -20, 5 + step, 6 + step, "cobble_1")

# Rear hall and the colonnade behind it.
wall(-48, 48, 12, 34, 5, 34, 8)
temple.box(-46, 46, 10, 13, 5, 10, "cobble_2")
for x in range(-42, 43, 12):
    temple.box(x - 1, x + 2, 7, 10, 10, 32, RED)
    if abs(x) > 12:
        temple.box(x - 1, x + 2, 36, 39, 5, 32, RED)
temple.box(-46, 46, 36, 38, 29, 32, RED)
temple.box(-46, 46, 7, 10, 30, 33, RED)
temple.box(-34, 34, 34, 35, 20, 22, RED)
# The round wooden door at the back, with gold work.
for x in range(-11, 11):
    for z in range(-11, 11):
        distance = hypot(x + 0.5, z + 0.5)
        if distance < 10.6:
            color = "temple_red_2" if distance > 9 else "temple_gold" if x in (-1, 0) or z in (-1, 0, 4, -5) and abs(x) < 6 else (
                "bark", "bark_dark")[x % 2]
            temple.box(x, x + 1, 34, 36, 16 + z, 17 + z, color)
roof(0, 24, 56, 20, 34, 13, 5)
roof(-44, 20, 17, 21, 37, 9, 5)
roof(44, 20, 17, 21, 37, 9, 5)
# Gold brackets under the eaves.
for x in range(-52, 53, 8):
    temple.box(x, x + 2, 3, 6, 33, 35, "temple_gold")

# Side wings and front walls around the court.
for side in (-1, 1):
    x0, x1 = (40, 50) if side > 0 else (-50, -40)
    wall(x0, x1, -34, 12, 5, 21, 4, "y")
    roof((x0 + x1) // 2, -11, 10, 26, 21, 7, 4)
    a, b = (16, 50) if side > 0 else (-50, -16)
    wall(a, b, -36, -30, 5, 21, 3)
    roof((a + b) // 2, -33, 19, 9, 21, 7, 4)
    # Lantern posts on the front corners.
    x = side * 53 - 1
    temple.box(x - 1, x + 3, -39, -35, 5, 30, RED)
    temple.box(x - 2, x + 4, -40, -34, 30, 32, "roof_2")
    temple.box(x - 1, x + 3, -39, -35, 32, 36, "temple_gold")
    temple.box(x - 2, x + 4, -40, -34, 36, 38, "roof_2")
    temple.box(x, x + 2, -38, -36, 38, 41, "roof_2")

# Gatehouse: a round red gate with gold characters under its own roof.
temple.box(-16, 16, -36, -28, 5, 30, RED)
temple.box(-12, 12, -37, -28, 5, 27, "roof_2")
for x in range(-12, 12):
    for z in range(-12, 12):
        distance = hypot(x + 0.5, z + 0.5)
        if distance < 11.4 and 16 + z >= 5:
            temple.box(x, x + 1, -39, -36, 16 + z, 17 + z, "temple_red_2" if distance > 9.6 or x in (-1, 0) else "temple_red")
SIGN = ("..GG..", "GGGGGG", "..GG..", "GGGGGG", ".GGGG.", "G.GG.G", "..GG..", ".GGGG.")
temple.sprite([("".join(c * 2 for c in line)) for line in SIGN for _ in range(2)], -6, 23, -40, {"G": "temple_gold"})
for x in (-16, 13):
    temple.box(x, x + 3, -40, -35, 5, 32, RED)
    temple.box(x, x + 3, -41, -40, 26, 29, "temple_gold")
roof(0, -33, 21, 11, 30, 8, 5)
temple.round("y", (0, 35), -43, -41, 3.6, "temple_gold")

# The tower: three tiers, each with a sweeping roof, round windows and banners.
for half, z0, z1, eave, rise in ((11, 45, 58, 17, 7), (8, 63, 75, 13, 6), (5, 80, 85, 9, 9)):
    temple.box(-half, half, 24 - half, 24 + half, z0, z1, "rocket_white")
    for x in (-half, half - 2):
        for y in (24 - half, 22 + half):
            temple.box(x, x + 2, y, y + 2, z0, z1, RED)
    for z in (z0, z1 - 2):
        temple.box(-half, half, 24 - half - 1, 24 + half + 1, z, z + 2, RED)
        temple.box(-half - 1, half + 1, 24 - half, 24 + half, z, z + 2, RED)
    if half > 5:
        emblem(0, 23 - half, (z0 + z1) // 2, "front")
        emblem(0, 24 + half, (z0 + z1) // 2, "back")
    roof(0, 24, eave, eave, z1, rise, 4, ridge=False)
for side in (-1, 1):
    temple.box(*sorted((side * 9, side * 18)), 17, 18, 74, 75, "temple_gold")
    x = side * 16 - 2
    temple.box(x, x + 4, 17, 18, 64, 74, lambda x, y, z: "temple_gold" if z in (66, 69, 72) else "temple_red")
temple.box(-1, 1, 23, 25, 92, 98, "temple_gold")
for side in (-1, 1):
    for step in range(4):
        x = side * (1 + step) - (side < 0)
        temple.box(x, x + 1, 23, 25, 97 + step, 99 + step, "temple_gold")

# Life in the courtyard: a well, a training post, shrubs and lanterns.
temple.round("z", (-14, -6), 10, 14, 4, "cobble_1", inner=2)
temple.box(12, 14, -8, -6, 10, 20, "bark")
temple.box(9, 17, -8, -6, 16, 18, "bark_dark")
temple.ball((-26, 0, 13), (3, 3, 4), ("pine_2", "pine_3"))
temple.ball((27, -12, 12), (3, 3, 3), ("lime_2", "lime_3"))
temple.box(24, 28, 0, 4, 10, 14, "teal_2")
temple.box(-30, -27, -16, -13, 10, 15, "temple_gold")
temple.box(-5, 5, 2, 7, 10, 12, "cobble_1")
for x, y in ((-54, 38), (52, 38), (-55, 12), (54, 6)):
    temple.ball((x, y, 6), (3, 3, 3), ("aloe_3", "aloe_4"), lambda x, y, z: z >= 5)
finish_voxels("lego_monastery", temple, (0.570, 0.414, 0.469), 40000)
