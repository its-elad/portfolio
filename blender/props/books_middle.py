import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from book_shapes import upright
from export import finish
from voxel_lib import Part, new_scene

new_scene()
books = Part("books_middle")
for i, (color, ink, height, title) in enumerate((
    ("charcoal", "warm_gray", 0.211, (2, 0, 2, 2, 2, 0, 7)),
    ("walnut", "chair_trim", 0.237, (5, 0, 2, 0, 2, 0, 3)),
    ("joycon_coral", "white", 0.265, (2, 2, 3, 7, 5, 2, 2)),
    ("chair_taupe", "key_pink", 0.234, (7, 7, 0, 3, 0, 7, 7)),
    ("green", "white", 0.270, (2, 3, 7, 0, 6, 7, 0)),
    ("charcoal", "silver", 0.215, (7, 7, 0, 7, 0, 2, 2)),
    ("key_blue", "cream", 0.263, (2, 2, 2, 0, 7, 0, 2)),
    ("blue", "charcoal", 0.249, (7, 0, 7, 7, 7, 0, 7)),
    ("walnut", "oak_light", 0.183, (3, 2, 6, 0, 2, 0, 0)),
)):
    x = 0.152 if i == 8 else -0.152 + i * 0.036
    upright(books, 0.036 if i in (0, 8) else 0.032, 0.20 - (i % 3) * 0.012, height, x,
            color, ink, title, -0.14 if i == 8 else 0)
finish(books.build(), size=(0.34, 0.20, 0.27), max_triangles=1500)
