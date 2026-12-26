import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxels import Voxels, finish_voxels, noise

new_scene()
stack = Voxels(0.005)


def book(cx, cy, width, depth, z, height, cover, spine):
    """A hardback lying flat, its spine to the front and pages inset on the other sides."""
    x0, x1, y0, y1 = cx - width // 2, cx + width // 2, cy - depth // 2, cy + depth // 2
    top = z + height
    stack.box(x0 + 2, x1 - 2, y0 + 1, y1 - 2, z + 1, top - 1,
              lambda x, y, z: "page_line" if z % 2 else "page")
    stack.box(x0, x1, y0, y1, z, z + 1, cover)
    stack.box(x0, x1, y0, y1, top - 1, top, cover)
    stack.box(x0, x1, y0, y0 + 2, z, top, cover)
    stack.sprite(spine, x0 + 2, top - 2, y0, {
        "G": "gilt", "g": "lantern_gold", "W": "page", "T": "book_teal", "R": "book_rose", "C": "joycon_cyan",
        "O": "clay_1", "r": "red", "L": "leaf_light", "K": "book_navy"})
    return x0, y0, top


book(0, 0, 60, 44, 0, 11, "book_brown", (
    "GG.GG....................................................GG.GG"[:56],
    "GG.GG..............................................GG.GG",
    "GG.GG....WWWW...GGGGGG...GGGG...WWWWW....GGGG......GG.GG".replace("W", "G"),
    "GG.GG....GGGG...GGGGGG...GGGG...GGGGG....GGGG......GG.GG",
    "GG.GG..............................................GG.GG",
    "GG.GG..............................................GG.GG",
))
book(-1, 0, 54, 40, 11, 10, "book_navy", (
    "...GGG.G..........................................",
    "...GGG.G.WW...WWW...WW...WWW..WW...WWWW...WWW.....",
    "...G.G.G.WW...WWW...WW...WWW..WW...WWWW...WWW.....",
    "...GGG.G.WW...WWW...WW...WWW..WW...WWWW...WWW.....",
    "...GGG.G..........................................",
))
book(2, 1, 50, 38, 21, 10, "book_rose", (
    "RRRRRRRRRRRRRRRRRRTTTTTTTTTTTTTTTTTTTTTTTTTTTT",
    ".WWWWWWWWWWWWWWW..TTCCTTTCTTCCCTTTCTTTCCTTTCTT",
    ".WCCCCCCCCCCCCCW..TTTCTTTCTTCTTTTTCTTTTCTTTCTT",
    ".WCCCCCCCCCCCCCW..TCCCTCCCTTCCTTCCCTTTCCCTTCTT",
    ".WWWWWWWWWWWWWWW..TTTTTTTTTTTTTTTTTTTTTTTTTTTT",
))
x0, y0, top = book(-1, 0, 44, 32, 31, 9, "book_teal", ("",))

# The top book's cover runs from teal through a sunset to green, over the spine too.
for x in range(x0, x0 + 44):
    across = (x - x0) / 44
    for y in range(y0, y0 + 32):
        wobble = across + (noise(x // 2, y // 2, 1) - 0.5) * 0.12
        color = "book_teal" if wobble < 0.40 else "clay_1" if wobble < 0.50 else "gilt" if wobble < 0.60 else "book_green"
        stack.put(x, y, top - 1, color)
        if y < y0 + 2:
            stack.box(x, x + 1, y, y + 1, top - 9, top - 1, color)
stack.ball((x0 + 22, y0 + 17, top - 0.5), (6, 8, 0.8), ("red", "page", "clay_1"))
WORDS = {"W": "page", "G": "gilt"}
stack.sprite(("WWW.W.W", "W...WWW", "WW..W.W", "W...W.W", "WWW.W.W", ".......", "WWWWWWW", ".......", "WWW.WWW"),
             x0 + 5, y0 + 24, top - 1, WORDS, "top")
stack.sprite(("GG..GG", "GGG.GG", "..GG..", "GG..GG"), x0 + 34, y0 + 21, top - 1, WORDS, "top")
stack.sprite(("WWW.WW", "WW.WWW"), x0 + 5, top - 4, y0, WORDS)
stack.sprite(("GG.GG", "GG.GG"), x0 + 34, top - 4, y0, WORDS)
finish_voxels("books_stack", stack, (0.30, 0.22, 0.20), 3000)
