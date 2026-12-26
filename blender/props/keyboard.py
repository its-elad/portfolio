import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxels import Voxels, finish_voxels

new_scene()
board = Voxels(0.005)
UNIT = 8

# The case climbs in steps toward the back.
board.box(-68, 68, 0, 52, 0, 3, "gear_2")
for row in range(6):
    board.box(-68, 68, 2 + row * UNIT - 2 * (row == 0), 2 + (row + 1) * UNIT + 2 * (row == 5),
              3, 6 + row // 2, "warm_gray")
    board.box(-65, 65, 2 + row * UNIT, 2 + (row + 1) * UNIT, 4 + row // 2, 6 + row // 2, "silver")
board.box(-68, 68, 0, 52, 3, 4, "gear_1")

G, W, P, L, B, Y, C, S = ("gray", "white", "key_pink", "key_lavender", "key_blue", "key_yellow",
                          "charcoal", "warm_gray")
rows = (
    ((1.25, G), (1.25, G), (1.25, G), (6.25, W), (1, L), (1, B), (1, B), (1, Y), (1, Y), (1, Y)),
    ((2.25, G), *[(1, W)] * 10, (1.75, B), (1, L), (1, Y)),
    ((1.75, G), *[(1, W)] * 11, (2.25, P), (1, L)),
    ((1.5, G), *[(1, W)] * 12, (1.5, S), (1, L)),
    (*[(1, W)] * 13, (2, S), (1, C)),
    ((1, P), *[(1, W)] * 4, *[(1, S)] * 4, *[(1, W)] * 4, (1, S), (1, C), (1, C)),
)
for row, keys in enumerate(rows):
    x, y, z = -64, 2 + row * UNIT, 6 + row // 2
    for units, color in keys:
        width = round(units * UNIT)
        side = "silver" if color == W else color
        board.box(x, x + width - 1, y, y + UNIT - 1, z, z + 3, side)
        board.box(x, x + width - 1, y + 1, y + UNIT - 1, z + 3, z + 4, side)
        board.box(x + 1, x + width - 2, y + 1, y + UNIT - 2, z + 4, z + 5, color)
        x += width
finish_voxels("keyboard", board, (0.68, 0.26, 0.065), 9000)
