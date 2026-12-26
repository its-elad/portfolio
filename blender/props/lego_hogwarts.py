import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from math import hypot

from voxel_lib import new_scene
from voxels import Voxels, finish_voxels, noise

new_scene()
castle = Voxels(0.0041)
SEA = lambda x, y, z: "sea_foam" if noise(x // 2, y, 5) > 0.95 else ("sea_1", "sea_2", "sea_2", "sea_3")[int(noise(x // 3, y // 2, 3) * 4)]
WALL = lambda x, y, z: ("sand_1", "sand_1", "sand_2")[int(noise(x // 3, y // 3, z // 3) * 3)]
SLATE = lambda x, y, z: "slate_3" if z % 3 == 0 else ("slate_1", "slate_2")[int(noise(x // 2, y // 2, z // 3) * 2)]
WIDE, DEEP = 62, 44
GROUND = 30

castle.box(-WIDE, WIDE, -DEEP, DEEP, 0, 3, "base_black")
castle.box(-WIDE + 2, WIDE - 2, -DEEP + 2, DEEP - 2, 3, 5, SEA)


def ground(x, y):
    """Two crags with a channel between them at the front."""
    left = 1.25 - hypot((x + 34) / 27, (y - 6) / 33)
    right = 1.25 - hypot((x - 26) / 30, (y - 8) / 33)
    back = 1.15 - hypot((x + 4) / 34, (y - 26) / 20)
    return max(left, right, back)


# Cliffs: upright slabs of different heights, broken off in steps.
for x in range(-WIDE + 3, WIDE - 3):
    for y in range(-DEEP + 3, DEEP - 3):
        slab_x, slab_y = (x + y // 7) // 4, (y + x // 9) // 5
        inside = ground(slab_x * 4 + 2, slab_y * 5 + 2)
        chip = noise(slab_x, slab_y, 1)
        top = 5 + min(GROUND - 5, round(62 * inside + 13 * (chip - 0.6)))
        if inside > 0.02 and top > 6:
            tone = ("rock_1", "rock_2", "rock_2", "rock_3")[int(noise(slab_x, slab_y, 2) * 4)]
            castle.box(x, x + 1, y, y + 1, 4, top, tone)
            if top >= GROUND - 3 and noise(x // 3, y // 3, 6) > 0.35:
                castle.put(x, y, top - 1, ("moss_1", "moss_2", "lime_4")[int(noise(x // 2, y // 2, 8) * 3)])


def cone(cx, cy, z0, radius, height):
    """A tall stepped spire with a thin finial."""
    for i in range(height):
        r = (radius + 0.7) * (1 - i / height)
        castle.round("z", (cx, cy), z0 + i, z0 + i + 1, max(r, 0.9), SLATE)
    castle.box(cx - 0.4, cx + 0.6, cy - 0.4, cy + 0.6, z0 + height, z0 + height + 4, "slate_3")


def tower(cx, cy, radius, top, spire, base=GROUND - 14):
    castle.round("z", (cx, cy), base, top, radius, WALL)
    for z in (top - 2, top - round(radius * 2.4)):
        castle.round("z", (cx, cy), z, z + 1, radius + 0.8, "sand_3")
    castle.round("z", (cx, cy), top - 1, top, radius + 0.9, "sand_2")
    windows = range(max(base + 16, GROUND + 4), top - 5, 8)
    for z in windows:
        for side in (-1, 1):
            face = round(cy + side * radius) - (side > 0)
            castle.box(cx - 0.5, cx + 0.5, face - 1, face + 1, z, z + 4, "window")
            face = round(cx + side * radius) - (side > 0)
            castle.box(face - 1, face + 1, cy - 0.5, cy + 0.5, z, z + 4, "window")
    cone(cx, cy, top, radius, spire)


def hall(x0, x1, y0, y1, top, pitch, along="x", base=GROUND - 12):
    """A wing with tall windows and a pitched slate roof."""
    castle.box(x0, x1, y0, y1, base, top, WALL)
    castle.box(x0 - 1, x1 + 1, y0 - 1, y1 + 1, top - 2, top, "sand_3")
    for x in range(x0 + 2, x1 - 2, 4):
        for y in (y0, y1 - 1):
            castle.box(x, x + 2, y, y + 1, GROUND + 3, top - 4, "window")
            castle.box(x + 2, x + 4, y - (y == y0), y + 1 + (y != y0), GROUND, top - 3, "sand_2")
    for y in range(y0 + 2, y1 - 2, 4):
        for x in (x0, x1 - 1):
            castle.box(x, x + 1, y, y + 2, GROUND + 3, top - 4, "window")
            castle.box(x - (x == x0), x + 1 + (x != x0), y + 2, y + 4, GROUND, top - 3, "sand_2")
    half = (y1 - y0 if along == "x" else x1 - x0) / 2 + 1
    for i in range(pitch):
        inset = half * i / pitch
        if along == "x":
            castle.box(x0 - 1, x1 + 1, y0 - 1 + inset, y1 + 1 - inset, top + i, top + i + 1, SLATE)
        else:
            castle.box(x0 - 1 + inset, x1 + 1 - inset, y0 - 1, y1 + 1, top + i, top + i + 1, SLATE)


# Great hall on the left crag, the middle wings and the terraces behind.
hall(-55, -39, -16, 24, 50, 13, "y")
hall(-34, -8, 4, 20, 48, 9)
hall(-10, 12, 10, 28, 44, 9)
hall(12, 48, 6, 22, 50, 10)
hall(26, 40, -8, 8, 44, 9, "y")
castle.box(-36, 40, 24, 34, 12, 33, WALL)
for x in range(-36, 40, 4):
    castle.box(x, x + 2, 24, 34, 33, 35, "sand_2")

# The wide tower with its great cone, and the taller clock tower.
tower(-26, 6, 8.5, 76, 38)
for dx, dy in ((-9, 0), (9, 0), (0, -9)):
    castle.round("z", (-26 + dx, 6 + dy), 66, 78, 1.9, WALL)
    cone(-26 + dx, 6 + dy, 78, 1.6, 12)
castle.box(13, 27, 2, 16, 16, 94, WALL)
for z in (52, 70, 90):
    castle.box(12, 28, 1, 17, z, z + 2, "sand_3")
for z in range(56, 86, 9):
    for x in (15, 19, 23):
        castle.box(x, x + 2, 2, 3, z, z + 5, "window")
        castle.box(x, x + 2, 15, 16, z, z + 5, "window")
    for y in (4, 8, 12):
        castle.box(13, 14, y, y + 2, z, z + 5, "window")
        castle.box(26, 27, y, y + 2, z, z + 5, "window")
castle.round("y", (20, 81), 1, 3, 4.6, "sand_3")
castle.round("y", (20, 81), 0, 2, 3.6, "rocket_white")
castle.box(19.6, 20.6, 0, 1, 81, 84, "window")
castle.box(20, 22.6, 0, 1, 80.6, 81.6, "window")
for i in range(17):
    inset = i * 0.42
    castle.box(12 + inset, 28 - inset, 1 + inset, 17 - inset, 94 + i, 95 + i, SLATE)
for x in (13, 27):
    for y in (2, 16):
        castle.round("z", (x, y), 84, 100, 2.1, WALL)
        cone(x, y, 100, 1.8, 13)

for at in ((-55, -17, 3, 54, 18), (-39, -17, 3, 54, 18), (-55, 24, 3, 54, 18), (-39, 24, 3, 52, 16),
           (-13, 3, 3, 50, 19), (7, 2, 3.6, 50, 20),
           (12, -6, 4.2, 50, 22), (33, -9, 3.2, 48, 18), (46, 4, 4.6, 68, 28),
           (50, 20, 3.4, 54, 20), (33, 26, 4, 58, 22), (-20, 28, 4.6, 54, 21), (2, 31, 4.2, 52, 20),
           (18, 30, 3.4, 46, 17)):
    tower(*at)

# The arched colonnade across the channel, with crenellations.
for x in range(-20, 11):
    pillar = (x + 20) % 6 < 2
    for y in range(-14, -8):
        low = 4 if pillar else 23 - abs((x + 20) % 6 - 3.5) // 1
        castle.box(x, x + 1, y, y + 1, low, 29, WALL)
        if pillar and y == -14:
            castle.box(x, x + 1, y - 1, y, 4, 27, "sand_2")
    castle.box(x, x + 1, -15, -7, 27, 29, "sand_3")
    if x % 4 < 2:
        castle.box(x, x + 1, -15, -13, 29, 31, "sand_2")
castle.box(-20, 11, -9, 6, 4, 28, WALL)

# A stair path winds down the left crag to a hut on the shore.
path = [(-46, -22, 29), (-52, -27, 25), (-42, -31, 20), (-30, -34, 14), (-20, -37, 7)]
for (ax, ay, az), (bx, by, bz) in zip(path, path[1:]):
    steps = max(abs(bx - ax), abs(by - ay))
    for i in range(steps + 1):
        t = i / steps
        x, y, z = round(ax + (bx - ax) * t), round(ay + (by - ay) * t), round(az + (bz - az) * t)
        castle.box(x - 2, x + 2, y - 2, y + 2, 4, z, "rock_3")
        castle.box(x - 2, x + 2, y - 2, y + 2, z, z + 1, "bark" if i % 3 else "tray_tan_2")
        castle.box(x - 2, x + 2, y - 2, y + 2, z + 1, z + 9, None)
        if i % 3 == 0:
            castle.box(x, x + 1, y - 3, y - 2, max(4, z - 2), z + 3, "bark_dark")
castle.box(-19, -12, -40, -33, 4, 12, WALL)
castle.box(-17, -15, -41, -40, 5, 9, "window")
for i in range(5):
    castle.box(-20 + i, -11 - i, -41 + i, -32 - i, 12 + i, 13 + i, "ship_red")

for cx, cy, low, tall in ((-57, 2, 16, 12), (-49, -23, 22, 11), (-32, -26, 16, 10), (52, 6, 20, 11), (47, -14, 14, 10),
                         (20, -21, 14, 10), (54, 26, 14, 11)):
    castle.box(cx, cx + 1, cy, cy + 1, low - 6, low + 3, "bark_dark")
    for i in range(tall):
        castle.round("z", (cx + 0.5, cy + 0.5), low + 2 + i, low + 3 + i, 3.1 * (1 - i / tall) + 0.6 * (i % 3 == 0), ("pine_3", "pine_4"))

# The red-brown ship at anchor: a curved hull, two masts, furled sails and a pennant.
for i in range(24):
    x = 32 + i
    t = abs(i - 11.5) / 12
    half = max(1, round(5 * (1 - t ** 2.4)))
    rise = round(5 * t ** 2)
    for z in range(4 + rise // 2, 11 + rise):
        inset = max(0, 7 - z) // 2
        castle.box(x, x + 1, -34 - half + inset, -34 + half - inset, z, z + 1,
                   "gilt" if z == 9 + rise else "ship_red" if z % 3 else "boot_dark")
for x, tall in ((38, 34), (46, 38), (51, 26)):
    castle.box(x, x + 1, -35, -34, 10, tall, "bark_dark")
    for z in (tall - 14, tall - 7):
        castle.box(x, x + 1, -40 + (tall - z) % 3, -29, z, z + 1, "bark")
        castle.box(x - 1, x + 1, -39, -30, z - 2, z, "ship_red" if z == tall - 7 else "cart_cream_1")
    castle.box(x, x + 4, -35, -34, tall - 2, tall, "red")
castle.box(26, 33, -35, -34, 15, 16, "bark_dark")
finish_voxels("lego_hogwarts", castle, (0.508, 0.361, 0.484), 45000)
