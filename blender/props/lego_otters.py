import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxels import Voxels, finish_voxels, noise, patches

new_scene()
lake = Voxels(0.005)
WATER = patches(("water_1", "water_1", "water_2", "water_3"), 2)
FUR = lambda x, y, z: "otter_3" if x % 5 == 0 else ("otter_1", "otter_1", "otter_2")[int(noise(x // 3, y // 3, z // 2) * 3)]
CREAM = patches(("otter_cream", "otter_cream", "otter_cream_2"), 3)


def shore(x, y):
    """Distance inside the outline: a plate with stepped corners and bays along the sides."""
    a, b = abs(x + 0.5), abs(y + 0.5)
    half_x = 34 if b < 10 else 31 if b < 17 else 26
    half_y = 27 if a < 13 else 25 if a < 24 else 21
    return min(half_x - a, half_y - b)


for x in range(-34, 34):
    for y in range(-27, 27):
        inside = shore(x, y)
        if inside > 0:
            lake.box(x, x + 1, y, y + 1, 0, 5, "base_black" if (x + y) % 4 else "base_black_2")
            if inside > 1.6:
                lake.box(x, x + 1, y, y + 1, 5, 7, WATER)
                if noise(x // 2, y // 2, 4) > 0.9:
                    lake.put(x, y, 7, "water_1")

# The otter floats on its back: head at one end, looking along its belly to the tail.
up = lambda x, y, z: z >= 7
lake.ball((0, 0, 11), (20, 9, 9), FUR, up)
lake.ball((14, 0, 9), (15, 7.5, 6), FUR, up)
lake.ball((-11, 0, 12), (9, 8, 9), FUR, up)
lake.box(-9, 14, -4, 4, 18, 20, lambda x, y, z: "otter_2" if x % 5 == 0 else "otter_1")
lake.box(12, 31, -5, 5, 7, 11, FUR)
lake.box(29, 33, -3, 3, 7, 10, FUR)

lake.box(-26, -16, -5, 5, 8, 16, FUR)
# Head, facing +x: cream block with a black nose, eyes, ears and whiskers.
lake.box(-29, -16, -7, 7, 15, 29, CREAM)
lake.box(-28, -17, -8, 8, 17, 27, CREAM)
lake.box(-27, -18, -6, 6, 29, 31, CREAM)
lake.box(-30, -28, -5, 5, 17, 27, CREAM)
lake.box(-17, -13, -6, 6, 16, 22, "otter_cream")
lake.box(-13, -12, -4, 4, 17, 21, "otter_cream")
lake.box(-14, -11, -2, 2, 20, 23, "eye_black")
lake.box(-12, -11, -1, 1, 18, 20, "leather_2")
for y0 in (-6, 4):
    lake.box(-17, -15, y0, y0 + 2, 23, 26, "eye_black")
    lake.put(-15, y0, 25, "white")
for y0 in (-10, 7):
    lake.box(-24, -20, y0, y0 + 3, 24, 28, "otter_2")
for y0 in (-8, 7):
    for z in (17, 19):
        lake.box(-15, -12, y0, y0 + 1, z, z + 1, "page")

# The pup lies on the chest, and black paws hold it there.
lake.ball((2, 0, 20), (7, 4.4, 4), FUR)
lake.box(-6, 1, -4, 4, 19, 26, CREAM)
lake.box(1, 2, -2, 2, 20, 23, "otter_cream")
lake.box(2, 3, -1, 1, 22, 23, "eye_black")
for y0 in (-3, 2):
    lake.box(1, 2, y0, y0 + 1, 23, 25, "eye_black")
for y0 in (-5, 3):
    lake.box(-5, -3, y0, y0 + 2, 24, 27, "otter_2")
for side in (-1, 1):
    lake.tube([(-10, side * 8, 14), (-3, side * 9, 16), (2, side * 6, 20)], [3.2, 2.8, 2.2], FUR)
    paw = side * 5 - 2
    lake.box(1, 6, paw, paw + 4, 18, 22, "eye_black")
    lake.box(6, 8, paw, paw + 1, 18, 21, "eye_black")
    lake.box(6, 8, paw + 2, paw + 3, 18, 21, "eye_black")
    lake.box(9, 15, side * 7 - 2, side * 7 + 2, 13, 18, "eye_black")
    # Webbed flippers: five ribs fan up from each foot.
    for toe in range(5):
        lean = (toe - 2) * 1.7
        tall = 17 - abs(toe - 2) * 1.5
        for i in range(round(tall)):
            x = 23 + toe * 1.8 + i * 0.35
            y = side * (6 + i * 0.3) + lean * 0.35 * (i / tall)
            lake.box(x, x + 2, y - 1, y + 1, 9 + i, 10 + i, "eye_black" if toe % 2 == 0 else "charcoal")

# Lily pad with a bloom, white flowers in leaves, reeds and a sandy rock.
lake.ball((-22, -14, 7.5), (6, 5, 1), "petal")
lake.ball((-22, -14, 9), (3, 2.6, 1.2), "key_yellow")
for cx, cy, spread, count in ((-9, -17, 6, 9), (18, -15, 6, 9), (-24, 13, 6, 9), (22, 14, 5, 7)):
    for i in range(count):
        x, y = round(cx + (noise(i, cx, 1) - 0.5) * spread * 2), round(cy + (noise(i, cy, 2) - 0.5) * 5)
        if shore(x, y) > 1.6 and shore(x + 1, y + 1) > 1.6:
            lake.box(x, x + 2, y, y + 2, 7, 8, "aloe_4")
            lake.box(x, x + 2, y, y + 2, 8 + i % 2, 9 + i % 2, "aloe_4" if i % 2 else "petal")
            lake.box(x, x + 2, y, y + 2, 9 + i % 2, 10 + i % 2, "petal" if i % 3 else "key_yellow")
for x, y, tall in ((2, -15, 7), (5, -14, 5), (8, -16, 8), (11, -14, 5), (-14, -14, 6), (-16, -16, 5),
                  (3, 15, 8), (6, 16, 6), (-5, 14, 6), (28, -9, 5)):
    lake.box(x, x + 1, y, y + 1, 7, 7 + tall, "reed_green")
    lake.box(x - 1, x, y, y + 1, 7 + tall - 3, 7 + tall - 1, "aloe_1")
lake.ball((10, 15, 8), (5, 3.4, 3.6), patches(("stone_1", "otter_cream_2", "stone_2"), 2), up)
finish_voxels("lego_otters", lake, (0.355, 0.270, 0.155), 14000)
