import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxels import Voxels, finish_voxels, noise

new_scene()
CELL = 0.005
HEIGHT = 11
stack = Voxels(CELL)


def cartridge(cx, cy, z, tones, accent):
    """Tones run light to dark. The connector edge faces the front."""
    light, middle, dark = tones
    x0, x1, y0, y1 = cx - 33, cx + 33, cy - 28, cy + 28
    stack.box(x0 + 1, x1 - 1, y0 + 1, y1 - 1, z, z + 1, dark)
    stack.box(x0, x1, y0, y1, z + 1, z + 4, middle)
    # The two halves of the shell meet in a groove.
    stack.box(x0 + 1, x1 - 1, y0 + 1, y1 - 1, z + 4, z + 5, dark)
    stack.box(x0, x1, y0, y1, z + 5, z + HEIGHT - 1, light)
    stack.box(x0 + 1, x1 - 1, y0 + 1, y1 - 1, z + HEIGHT - 1, z + HEIGHT, light)
    # Molded ridges along both ends, screws and notched corners.
    for side in (x0, x1 - 1):
        for y in (y0 + 5, y0 + 8, y1 - 9, y1 - 6):
            stack.paint(side, side + 1, y, y + 1, z + 1, z + HEIGHT - 1, dark)
    for x in (x0, x1 - 3):
        for y in (y0, y1 - 3):
            stack.box(x, x + 3, y, y + 3, z + 3, z + 6, None)
        stack.box(x, x + 3, y0, y0 + 1, z + 1, z + 3, dark)
    stack.box(x0 + 5, x0 + 9, y0, y0 + 1, z + 2, z + 7, dark)
    stack.box(x0 + 11, x0 + 40, y0, y0 + 1, z + 2, z + 7, dark)
    stack.box(x0 + 12, x0 + 39, y0, y0 + 1, z + 4, z + 6, accent)
    stack.box(x0 + 43, x0 + 55, y0, y0 + 2, z + 1, z + 8, None)
    stack.box(x0 + 43, x0 + 55, y0 + 2, y0 + 3, z + 1, z + 8, "black")
    stack.box(x0 + 57, x0 + 61, y0, y0 + 1, z + 2, z + 7, dark)


GRAY = ("cart_gray_1", "cart_gray_2", "cart_gray_3")
CREAM = ("cart_cream_1", "cart_cream_2", "cart_gray_3")
for i, (x, y, tones, accent) in enumerate((
    (0, 0, CREAM, "ink_purple"), (1, -1, GRAY, "book_navy"), (-1, 1, CREAM, "key_yellow"),
    (0, 0, GRAY, "key_lavender"),
)):
    cartridge(x, y, i * HEIGHT, tones, accent)

# The top cartridge: a raised plate, its label and the grip ribs beside it.
top = HEIGHT * 4
stack.box(-27, 27, -20, 27, top, top + 1, "cart_gray_1")
stack.box(-16, 21, -13, 22, top, top + 1, "black")


def label(x, y, z):
    """Colorful box art: a sky, a title, a crowd and a yellow ground."""
    row = (y + 11) // 2
    if row >= 13:
        return "book_navy"
    if row >= 10:
        return ("red", "page", "red", "clay_1")[int(noise(x // 2, row, 1) * 4)]
    if row >= 7:
        return ("sky", "sky", "page")[int(noise(x // 3, row, 2) * 3)]
    if row >= 3:
        return ("red", "gilt", "sky", "book_green", "page", "ink_magenta")[int(noise(x // 2, row, 3) * 6)]
    return ("gilt", "gilt", "clay_1")[int(noise(x // 3, row, 4) * 3)]


stack.box(-14, 19, -11, 20, top + 1, top + 2, label)
for x in range(-26, -17, 3):
    stack.box(x, x + 2, -16, 24, top + 1, top + 2, "cart_gray_2")
stack.box(22, 26, -14, 20, top + 1, top + 2, "cart_gray_2")
finish_voxels("retro_cases", stack, (0.340, 0.290, 0.230), 6000)
