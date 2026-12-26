import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from math import cos, pi, sin

from voxel_lib import new_scene
from voxels import Voxels, finish_voxels, noise

new_scene()
fig = Voxels(0.0034)
SKIN = lambda x, y, z: "tan_2" if noise(x // 3, y // 3, z // 4, 2) > 0.8 else "tan_1"
INK = lambda x, y, z: ("ink_1", "ink_1", "ink_2")[int(noise(x // 3, y // 3, z // 3) * 3)]

# A thick faceted base, fluted around the side.
for z in range(8):
    radius = 21.4 - (z == 0) - (z == 7) * 1.5
    fig.round("z", (0, 0), z, z + 1, radius, lambda x, y, z:
              "stand_1" if z == 7 or (x + y) % 5 else "stand_2")
# The puddle and the splashes that loop out of it.
for cx, cy, rx, ry in ((0, 2, 12, 9), (-9, 4, 8, 6), (9, 6, 8, 6), (2, -6, 9, 5), (-5, 11, 7, 5)):
    fig.ball((cx, cy, 8), (rx, ry, 1.9), INK, lambda x, y, z: z >= 8)
fig.tube([(-8, 7, 9), (-16, 9, 13), (-19, 9, 22), (-18, 9, 31), (-14, 9, 36)], [2.6, 3, 2.9, 2.6, 2.2], INK)
fig.tube([(9, 9, 9), (17, 10, 13), (20, 10, 22), (18, 10, 32), (13, 10, 36)], [2.6, 3, 2.9, 2.6, 2.2], INK)
loop = [(3 + 10.5 * cos(a), 15, 20 + 11 * sin(a)) for a in (i * pi / 8 for i in range(17))]
fig.tube(loop, 2.2, INK)

# Legs in a wide stance: sneakers, socks and shorts.
for side, foot_y, knee in ((-1, -5, (-9, -4, 25)), (1, -3, (9, -2, 25))):
    ankle = (side * 13, foot_y + 2, 17)
    fig.tube([(side * 4, 0, 33), knee, ankle], [3, 2.6, 2.1], SKIN)
    x0 = side * 14 - 4
    fig.box(x0, x0 + 8, foot_y - 8, foot_y + 7, 8, 10, "gear_2")
    fig.box(x0, x0 + 8, foot_y - 8, foot_y + 7, 10, 12, "white")
    fig.box(x0 + 1, x0 + 7, foot_y - 7, foot_y + 6, 12, 14, "white")
    fig.box(x0 + 1, x0 + 7, foot_y - 4, foot_y - 2, 11, 15, "gear_1")
    fig.box(x0 + 1, x0 + 7, foot_y - 1, foot_y + 1, 11, 15, "gear_1")
    fig.box(x0 + 1, x0 + 7, foot_y - 1, foot_y + 6, 14, 19, "white")
    fig.box(x0 + 1, x0 + 7, foot_y + 4, foot_y + 7, 11, 17, "red")
    fig.box(x0 + 2, x0 + 6, foot_y - 1, foot_y, 15, 18, "red")
    fig.tube([(side * 3, 0, 34), (side * 7, -2, 28)], [4.4, 4], "eye_black")
fig.ball((0, 0, 35), (8, 6, 4), "eye_black")
fig.box(4, 6, -6, -4, 27, 36, "ink_2")

# T-shirt, sleeves and arms; the left hand grips the bow.
for z in range(36, 53):
    half = 7.4 + (z > 44) * 1.4 - (z > 50) * 2
    fig.ball((0, 0, z), (half, 5.4, 1), "white")
fig.box(-6, 6, -6, -5, 37, 38, "coat_shade")
fig.box(3, 6, -7, -5, 42, 45, "ink_2")
fig.box(-4, 4, -5, 5, 52, 54, "white")
fig.tube([(-8, 0, 49), (-11, 0, 45)], [3.4, 3.2], "white")
fig.tube([(8, 0, 49), (11, -1, 45)], [3.4, 3.2], "white")
fig.tube([(-11, 0, 44), (-13, -1, 36), (-12, -3, 28)], [2.2, 2, 2], SKIN)
fig.ball((-12, -4, 26), (2.6, 2.4, 3), SKIN)
fig.tube([(11, -1, 44), (14, -4, 37), (13, -9, 30)], [2.2, 2, 2], SKIN)
fig.ball((13, -10, 29), (3, 3, 3), SKIN)
fig.box(-11, -7, -4, 5, 49, 53, "ink_purple")

fig.box(-2, 2, -2, 3, 52, 57, "tan_2")
# Head: tan face, then the hair as a rounded cap with straight bangs.
fig.ball((0, -1, 63), (11, 10.5, 9.5), SKIN)


def bangs(x, y, z):
    return y > -4 and (z > 58 or y > 2) or z >= 69


fig.ball((0, 0, 65.5), (14.5, 14, 13), INK, bangs)
fig.box(-13, 13, 3, 14, 54, 66, INK)
fig.box(-11, 11, 12, 15, 53, 66, INK)
fig.box(-13, 13, 14, 15, 56, 57, "ink_2")
for x in (-7, -2, 3, 8):
    for z in range(69, 74):
        front = min((y for xx, y, zz in fig.cells if xx == x and zz == z), default=None)
        if front is not None:
            fig.put(x, front, z, "ink_3")
# The black mask joins both white eyes, painted on the curve of the face.
MASK = (
    ".KKK........KKK.",
    "KKKKKK....KKKKKK",
    "KWWWWKKKKKKWWWWK",
    "KWWKKWKKKKWKKWWK",
    "KKWKKWKKKKWKKWKK",
    ".KKWWKK..KKWWKK.",
    "..KKK......KKK..",
    "................",
    ".......TT.......",
    "................",
    ".....DDDDDD.....",
)
for row, line in enumerate(MASK):
    for column, letter in enumerate(line):
        x, z = column - 8, 67 - row
        front = min((y for xx, y, zz in fig.cells if xx == x and zz == z), default=0)
        if letter != ".":
            fig.put(x, front, z, {"K": "eye_black", "W": "white", "Y": "ink_1", "T": "tan_2", "D": "leather_2"}[letter])
for side in (-1, 1):
    for step in range(8):
        x = side * (12 + step) - (side < 0)
        fig.box(x, x + 1, -2, 3 - step // 3, 59 + step * 3 // 4, 67 - step // 6, "tan_1")

# Tentacles: a long one swinging out to a pale paddle, and a short twist in front.
fig.tube([(-12, 1, 68), (-15, 0, 60), (-18, 0, 52)], [3.8, 3.4, 3.2], INK)
for i in range(17):
    t = i / 16
    width = 3.2 + 3 * sin(t * pi * 0.8)
    middle = (-18 - 12 * t, 0, 52 - 17 * t)
    fig.ball(middle, (width, 2.2, width * 0.8), INK)
    if t > 0.35:
        fig.ball((middle[0], -2, middle[2]), (width - 1.3, 1.2, width * 0.8 - 1), "ink_pale")
        fig.ball((middle[0], 2, middle[2]), (width - 1.3, 1.2, width * 0.8 - 1), "ink_pale_2")
fig.tube([(12, -3, 68), (14, -5, 60), (11, -8, 53), (8, -9, 47)], [3.2, 3.2, 3, 2.2], INK)
fig.tube([(13, -7, 57), (11, -10, 53)], [1.6, 1.4], "ink_pale_2")
fig.ball((7, -10, 45), (2, 1.8, 2.4), "ink_3")

# The bow leans outward, gold on one face and brown on the other.
arc = [(6, -12, 10), (12, -13, 26), (18, -13, 42), (22, -13, 58), (25, -12, 72), (26, -12, 82)]
fig.tube(arc, 1.7, "bow_2")
fig.tube([(x - 1, y - 1, z) for x, y, z in arc], 1.1, "bow_1")
for z in (20, 34, 52, 66):
    fig.paint(-30, 30, -15, -7, z, z + 2, lambda x, y, z: "gilt" if fig.cells[x, y, z] in ("bow_1", "bow_2") else fig.cells[x, y, z])


def canister(a, b, radius):
    """A yellow bottle with grey couplings at both ends."""
    fig.tube([a, b], radius, "ink_2")
    for t0, t1, r in ((0, 0.04, radius + 0.5), (0.9, 0.96, radius + 0.5), (1.1, 1.2, radius - 1.4)):
        ends = [tuple(p + (q - p) * t for p, q in zip(a, b)) for t in (t0, t1)]
        fig.tube(ends, r, "gear_1" if t0 < 0.5 else "gear_2")


canister((19, -6, 48), (25, -5, 34), 3.7)
canister((21, 0, 54), (30, 1, 48), 2.6)
canister((26, -3, 44), (31, -1, 32), 2.4)
canister((20, 2, 40), (22, 3, 27), 2.4)
fig.tube([(17, -8, 46), (22, -6, 42), (28, -1, 41)], 1.6, "gear_2")
fig.ball((24, -2, 46), (3, 3, 3), "gear_1")

# Ink tank across the back, purple cap at the right shoulder.
canister((6, 9, 35), (-7, 9, 50), 4.2)
fig.tube([(-8, 9, 52), (-11, 9, 55)], 3.8, "ink_purple")
fig.ball((-12, 8, 57), (2.4, 2.4, 2.4), "ink_magenta")
fig.ball((-9, 11, 57), (2, 2, 2), "ink_magenta")
for x in (-6, 5):
    fig.box(x, x + 2, -7, -5, 40, 52, "gear_2")
finish_voxels("fig_inkling", fig, (0.235, 0.143, 0.286), 12000)
