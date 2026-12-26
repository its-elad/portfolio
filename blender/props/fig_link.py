import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxel_figures import figure_base
from voxels import Voxels, finish_voxels, noise

new_scene()
fig = Voxels(0.004)


def hair(x, y, z):
    """Locks: vertical strands with darker seams."""
    if (x + z // 7) % 8 == 0 or (z + x // 8 * 3) % 11 == 0:
        return "gold_hair_2"
    return ("gold_hair_1", "gold_hair_1", "gold_hair_1", "gold_hair_2")[int(noise(x // 4, y // 4, z // 5) * 4)]


def lock(x0, x1, y0, y1, top, tip):
    """A lock that hangs from `top` and narrows to a point at `tip`."""
    for z in range(tip, top):
        cut = max(0, 3 - (z - tip) // 2)
        left = min(cut, (x1 - x0 - 1) // 2)
        fig.box(x0 + left, max(x1 - cut // 2, x0 + left + 1), y0, y1, z, z + 1,
                "gold_hair_3" if x0 + left == x0 + min(cut, 1) and z < tip + 4 else hair)


# Boots, legs and tunic.
for x in (-12, 6):
    fig.box(x, x + 7, -8, 6, 0, 3, "leather_2")
    fig.box(x, x + 6, -6, 5, 3, 8, "leg_tan")
    fig.box(x, x + 6, -6, 5, 5, 6, "tray_tan_3")
fig.box(-13, 13, -10, 9, 7, 13, lambda x, y, z: "tunic_3" if z == 7 else "tunic_1")
fig.box(-12, 12, -9, 9, 13, 31, lambda x, y, z: "tunic_2" if z == 22 else "tunic_1")
fig.box(-13, 13, -10, 10, 12, 15, "leather_1")
fig.box(-3, 1, -11, -10, 12, 15, "gilt")
# White collar in a V.
for z in range(25, 31):
    half = (z - 24) * 0.9
    fig.box(-half, half, -10, -8, z, z + 1, "coat_white")
# The strap crosses from the right shoulder to the left hip, with gold and grey bands.
for i in range(44):
    x, z = -13 + i * 0.44, 31 - i * 0.40
    band = "gilt" if i // 3 == 4 else "gear_1" if i // 3 in (6, 7) else "leather_2" if i // 3 == 10 else "leather_1"
    fig.box(x, x + 5, -12, -9, z - 5, z, band)
for cx, cz in ((1, 15), (9, 15)):
    fig.round("y", (cx, cz), -14, -11, 3.1, "leather_1")
    fig.round("y", (cx, cz), -14, -13, 1.2, "eye_black")

for side in (-1, 1):
    def across(a, b):
        return (a, b) if side > 0 else (-b, -a)

    # Sleeves, white and grey cuffs, brown gloves.
    for z in range(20, 30):
        out = 17 + (z < 26) - (z > 28)
        fig.box(*across(12, out), -4, 5, z, z + 1, "tunic_2" if z == 20 else "tunic_1")
    fig.box(*across(12, 18), -5, 6, 17, 20, "coat_white")
    fig.box(*across(12, 18), -5, 6, 15, 17, "stone_2")
    fig.box(*across(13, 19), -6, 3, 12, 16, "leather_1")
    fig.box(*across(17, 19), -7, -4, 10, 13, "leather_2")

# The round device at the left hip, teal in a dark case.
for x0, x1, radius, color in ((14, 18, 4.9, "charcoal"), (18, 19, 3.6, "teal_2"), (18, 20, 1.8, "teal_1")):
    fig.round("x", (-5, 7), x0, x1, radius, color)

# Head.
fig.box(-13, 13, -13, 12, 30, 49, "skin")
fig.box(-13, 13, -13, -12, 34, 35, "skin_shade")
fig.box(-13, 13, -13, -12, 42, 43, "skin_shade")
fig.box(-15, 15, -10, 15, 33, 58, hair)
fig.box(-13, 13, -12, 16, 40, 60, hair)
fig.box(-17, 17, -6, 13, 40, 56, hair)
fig.box(-18, 18, -2, 10, 42, 52, hair)
fig.box(-11, 11, -10, 13, 60, 62, hair)

for side in (-1, 1):
    def across(a, b):
        return (a, b) if side > 0 else (-b, -a)

    for x in range(-5, 5):
        for z in range(-5, 5):
            if (x + 0.5) ** 2 + (z + 0.5) ** 2 < 15.5:
                fig.box(side * 9 + x, side * 9 + x + 1, -16, -13, 39 + z, 40 + z, "eye_black")
    fig.box(side * 9 - 2, side * 9 + 1, -17, -16, 40, 43, "white")
    fig.box(side * 9 + 1, side * 9 + 2, -17, -16, 37, 38, "key_blue")
    # The skin shows at the temple behind the side lock, with the ear in front of the hair.
    for step in range(8):
        fig.box(*across(16 + step, 17 + step), 0, 4 - step // 3, 35 + step * 3 // 4, 44 - step // 4, "skin")

# Uneven bangs swept to the sides, then long side locks in two layers.
for x0, x1, tip in ((-15, -10, 40), (-11, -5, 46), (-7, -1, 49), (-2, 4, 52), (3, 8, 50), (7, 12, 45), (10, 15, 38)):
    lock(x0, x1, -17, -12, 58, tip)
for x0, x1, tip in ((-12, -6, 51), (-5, 1, 53), (2, 9, 54)):
    lock(x0, x1, -19, -16, 58, tip)
for side in (-1, 1):
    def across(a, b):
        return (a, b) if side > 0 else (-b, -a)

    lock(*across(13, 17), -13, -6, 50, 24 + (side > 0) * 2)
    lock(*across(15, 19), -10, -4, 52, 31)
    lock(*across(16, 20), 4, 10, 52, 33)
    lock(*across(15, 18), 9, 15, 50, 29)
# Spikes on the crown lean back and outward.
for x, y, z, dx, dy in ((-10, -12, 58, -1, 0), (-4, -10, 60, -1, 1), (3, -12, 60, 1, 0), (9, -8, 58, 1, 1),
                       (-8, -2, 61, -1, 1), (0, -2, 62, 0, 1), (7, 1, 61, 1, 1), (-3, 7, 61, -1, 1),
                       (-14, 0, 55, -1, 0), (13, 2, 55, 1, 0), (5, 9, 60, 1, 1)):
    for step, half in enumerate((3, 3, 2, 1)):
        cx, cy = x + dx * step, y + dy * step
        fig.box(cx - half, cx + half, cy - half, cy + half + 1, z + step, z + step + 1, hair)

# Ponytail with its blue tie.
fig.box(-3, 3, 15, 19, 32, 36, "gold_hair_2")
fig.box(-4, 4, 18, 22, 33, 36, "tunic_1")
fig.box(-3, 3, 19, 25, 26, 33, hair)
fig.box(-2, 2, 21, 25, 23, 26, "gold_hair_3")
# Sword: from the left hip up to the right shoulder, its teal hilt outside the hair.
for i in range(60):
    x, z = 11 - i * 0.44, 11 + i * 0.40
    if i < 40:
        color = "gilt" if i < 6 else "leather_2" if i in (14, 15, 26, 27) else "leather_1"
        fig.box(x - 3, x + 3, 10, 14, z - 3, z + 3, color)
    elif i < 46:
        fig.box(x - 3, x + 3, 11, 15, z - 4, z + 4, "teal_1")
    elif i < 57:
        fig.box(x - 2, x + 2, 12, 16, z - 2, z + 2, "teal_2" if i % 4 < 2 else "teal_1")
    else:
        fig.box(x - 3, x + 3, 11, 17, z - 3, z + 3, "teal_1")
base = Voxels(0.004)
figure_base(base)
base.add(fig, dz=5)
finish_voxels("fig_link", base, (0.192, 0.176, 0.284), 7000)
