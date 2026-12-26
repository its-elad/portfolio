import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxel_figures import figure_base
from voxels import Voxels, finish_voxels

new_scene()
fig = Voxels(0.004)
HAIR = lambda x, y, z: "hair_silver_2" if z % 9 == 0 or (x == 0 and z > 50) else "hair_silver_1"
SHADE = lambda x, y, z: "hair_silver_3" if z % 9 == 0 else "hair_silver_2"

# Base: a studded black plate with raised blocks on two sides.
figure_base(fig)

# Boots, coat and belt.
for x in (-11, 5):
    fig.box(x, x + 6, -7, 6, 5, 11, lambda x, y, z: "boot_dark" if z < 6 else "boot")
    fig.box(x, x + 6, -9, -7, 5, 8, "boot")
    fig.box(x + 1, x + 6, -5, 5, 11, 14, "base_black")
fig.box(-14, 14, -10, 10, 13, 15, "trim_gold")
fig.box(-14, 14, -10, 10, 15, 21, lambda x, y, z: "coat_shade" if z == 15 else "coat_white")
fig.box(-13, 13, -9, 9, 21, 24, "eye_black")
fig.box(-12, 12, -9, 9, 24, 36, "coat_white")
fig.box(-12, 12, -9, 9, 34, 36, "trim_gold")
fig.box(-12, 12, -10, 10, 24, 26, "trim_gold")
# The open front: gold lapels around a black and white striped chest.
fig.box(-5, 5, -10, -9, 24, 35, "trim_gold")
fig.box(-3, 3, -11, -9, 21, 35, lambda x, y, z: "eye_black" if (z - 21) % 4 < 2 else "coat_white")
fig.box(-2, 2, -11, -10, 21, 24, "gear_1")

for side in (-1, 1):
    def across(a, b):
        return (a, b) if side > 0 else (-b, -a)

    # Sleeves, gold cuffs and hands.
    fig.box(*across(12, 16), -4, 5, 25, 34, "coat_white")
    fig.box(*across(12, 17), -5, 6, 22, 25, "trim_gold")
    fig.box(*across(13, 17), -5, 5, 25, 27, "coat_shade")
    fig.box(*across(13, 17), -5, 2, 18, 22, "skin")
    fig.box(*across(14, 16), -5, -2, 16, 18, "skin_shade")

# Head: a skin block with the hair stepped around its top, back and sides.
fig.box(-12, 12, -13, 10, 36, 60, "skin")
fig.box(-12, 12, -13, -12, 36, 38, "skin_shade")
fig.box(-15, 15, -10, 12, 44, 62, HAIR)
fig.box(-14, 14, -8, 13, 37, 62, HAIR)
fig.box(-12, 12, 13, 14, 41, 60, HAIR)
fig.box(-12, 12, -13, 13, 60, 65, HAIR)
fig.box(-9, 9, -11, 11, 65, 67, HAIR)
fig.box(-6, 6, -8, 8, 67, 68, HAIR)
fig.box(-14, 14, -10, 11, 62, 64, SHADE)
# Bangs part in the middle and fall away in steps on both sides.
for x in range(-14, 14):
    away = abs(x + 0.5)
    low = round(59 - away * 0.72) if away > 1 else 60
    if away > 11:
        low = 40
    fig.box(x, x + 1, -15, -12, low, 63, SHADE if away > 11 else HAIR)
    fig.box(x, x + 1, -15, -14, low, low + 1, "hair_silver_2")

for side in (-1, 1):
    def across(a, b):
        return (a, b) if side > 0 else (-b, -a)

    # Eyes stand one cell proud, each with two highlights.
    for x in range(-5, 5):
        for z in range(-5, 5):
            if (x + 0.5) ** 2 + (z + 0.5) ** 2 < 15.5:
                fig.box(side * 9 + x, side * 9 + x + 1, -16, -13, 46 + z, 47 + z, "eye_black")
    fig.box(side * 9 - 2, side * 9 + 1, -17, -16, 47, 50, "white")
    fig.box(side * 9 + 1, side * 9 + 2, -17, -16, 44, 45, "white")
    # Long ears point outward, narrowing to the tip.
    for step in range(9):
        fig.box(*across(14 + step, 15 + step), -5 + step // 4, 1, 43 + step * 3 // 4, 51 - step // 5, "skin")
    # Red drop earrings.
    fig.box(*across(15, 17), -4, -1, 35, 43, "drop_red")
    fig.box(*across(15, 17), -4, -1, 39, 40, "trim_gold")

    # Twin tails: a knot high on the head, then a long fall that thickens and tapers.
    fig.box(*across(12, 19), 4, 13, 59, 66, SHADE)
    fig.box(*across(14, 18), 5, 12, 66, 68, HAIR)
    for z in range(20, 62):
        out = 22 + (z < 52) - (z < 28) - (z < 24)
        inner = 16 + (z < 30) + (z < 24)
        front = 5 - (z < 54) - (z < 46) + (z < 30) + (z < 24)
        back = 15 + (z < 56) + (z < 48) - (z < 28) - (z < 24)
        strand = lambda x, y, z: "hair_silver_3" if y in (9, 10) and z < 58 else HAIR(1, y, z)
        fig.box(*across(inner, out), front, back, z, z + 1, strand)
finish_voxels("fig_frieren", fig, (0.184, 0.144, 0.272), 6000)
