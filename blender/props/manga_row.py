import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxels import Voxels, finish_voxels, noise

new_scene()
COUNT, WIDE, DEEP, TALL = 20, 9, 51, 72
row = Voxels(0.60 / (COUNT * WIDE))
INK = {
    "white": ("#", "red"), "blue": ("key_blue", "book_navy"), "pink": ("blush_1", "red"),
    "rose": ("key_pink", "red"), "mint": ("manga_mint", "book_teal"), "navy": ("manga_navy", "page"),
    "red": ("red", "gilt"), "tan": ("oak_light", "red"),
}
ORDER = ("white", "white", "white", "white", "blue", "white", "pink", "pink", "white", "pink", "rose",
         "mint", "mint", "white", "pink", "rose", "navy", "navy", "red", "tan")
HAIR = ("eye_black", "eye_black", "gold_hair_2", "book_brown", "hair_silver_2", "ink_magenta")

for book, kind in enumerate(ORDER):
    x0 = book * WIDE
    paper, title = INK[kind]
    paper = "page" if paper == "#" else paper
    row.box(x0 + 1, x0 + WIDE - 1, 1, DEEP, 0, TALL - 1, "page")
    row.box(x0 + 2, x0 + WIDE - 2, 1, DEEP, TALL - 1, TALL, "page")
    for x in (x0, x0 + WIDE - 1):
        row.box(x, x + 1, 1, DEEP, 0, TALL, "tray_tan_1" if x == x0 else "page_line")
    row.box(x0, x0 + WIDE - 1, 0, 1, 0, TALL, paper)
    row.box(x0 + WIDE - 1, x0 + WIDE, 0, 1, 0, TALL, "page_line")
    # The title: a column of letters about four cells wide.
    for glyph in range(8):
        z = 64 - glyph * 5
        for i in range(4):
            for j in range(4):
                if noise(i + glyph * 4, book // 2 + 3, j, 9) > 0.36:
                    row.put(x0 + 2 + i, 0, z + j, title)
    # A character's face under a colored cap of hair, then the number and the publisher.
    hair = HAIR[int(noise(book, 5, 1) * len(HAIR))]
    row.box(x0, x0 + WIDE - 1, 0, 1, 17, 26, hair if book % 3 else title)
    row.box(x0 + 1, x0 + 7, 0, 1, 17, 22, "skin")
    row.box(x0 + 2, x0 + 3, 0, 1, 19, 21, "eye_black")
    row.box(x0 + 5, x0 + 6, 0, 1, 19, 21, "eye_black")
    row.box(x0 + 2, x0 + 6, 0, 1, 7, 15, "charcoal" if kind != "navy" else "page")
    row.box(x0 + 3, x0 + 5, 0, 1, 2, 5, title)

LEFT = (
    ".KKKK.KKKK.KKKKK.",
    "..RRRRRKRRRRKRR..",
    ".RRKRRRRRRKRRRRR.",
    "..RRR.RRRRR.RRR..",
    ".................",
    "......BBBBBB.....",
    "....BBBBBBBBBB...",
    "...BBBFFFFBBBBB..",
    "..BBBFFFFFFFBBB..",
    "..BBFFFFFFFFFBB..",
    "..BBKKKFFKKKFBB..",
    "..BBFKKFFFKKFBB..",
    "..BFFFFFFFFFFFB..",
    "..BFFFFFMFFFFFB..",
    "..BBFFFFFFFFFBB..",
    "...BBFFKKKFFBB...",
    "...BBBFFFFFBBB...",
    "....BB.FFF.BB....",
    "...WWWWFFFWWWW...",
    "..WWWWWWWWWWWWW..",
    ".................",
    "..KKK.KKKK.KKK...",
    ".................",
)
RIGHT = (
    "KKKKK.KKK.KKKKKK.",
    ".RRRR.RRRR.RRRRR.",
    "RRRRRRRRRRRRRRRR.",
    ".RR.RRRR.RRRR.RR.",
    "...KKKKK.........",
    "..KKKKKKK..OOOO..",
    ".KKKKKKKKKOOOOOO.",
    ".KKFFFFKKOOFFFOO.",
    ".KFFFFFFKOFFFFFO.",
    ".KFKFFKFKOFKFKFO.",
    ".KFFFFFFOOFFFFFO.",
    "..FFMMFFOOFFMFFO.",
    "..KFFFFKPPFFFFPP.",
    ".RRRFFRRPPPFFPPP.",
    "RRRRRRRRRPPPPPPPO",
    "RRROORRRRPPWWPPPO",
    "ORROORRROPPWWPPOO",
    "OOORRRROOOPPPPOOO",
    "BOORRRROOWWPPOOBB",
    "BBOORROOWWWWOOBBB",
    ".BBOOOOWWWWWWBB..",
    "..KKKKK.KKK.KKK..",
    ".................",
)
ART = {"K": "eye_black", "R": "red", "B": "book_brown", "F": "manga_face", "M": "tan_2", "W": "page",
       "O": "tray_tan_1", "P": "key_pink"}
for art, x, face in ((LEFT, 0, "left"), (RIGHT, COUNT * WIDE - 1, "right")):
    row.box(x, x + 1, 0, DEEP, 0, TALL, "page")
    # Three cells to a pixel.
    big = [("".join(letter * 3 for letter in line)) for line in art for _ in range(3)]
    row.sprite(big, 0, 70, x, ART, face, mirror=face == "left")
finish_voxels("manga_row", row, (0.60, 0.17, 0.24), 12000)
