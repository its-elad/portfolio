import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from book_shapes import upright
from export import finish
from voxel_lib import Part, new_scene

new_scene()
books = Part("books_top")
centers = (-0.3436, -0.250, -0.181, -0.111, -0.041, 0.028, 0.098, 0.167, 0.237, 0.3436)
for i, (color, ink, height, lean, title) in enumerate((
    ("blue", "key_blue", 0.227, 0.145, (7, 4, 6, 2, 3, 1)),
    ("black", "cream", 0.287, 0, (7, 2, 6, 2, 3, 6, 5)),
    ("cabinet_inset", "leaf_light", 0.271, 0, (0, 1, 0, 0, 0)),
    ("charcoal", "white", 0.296, 0, (7, 3, 2, 6, 2, 7, 5)),
    ("joycon_cyan", "blue", 0.270, 0, (2, 2, 2, 2, 2, 2)),
    ("leaf_dark", "white", 0.300, 0, (6, 2, 3, 2, 6, 2, 3, 7)),
    ("red", "yellow", 0.288, 0, (2, 2, 2, 2, 2, 0, 7)),
    ("walnut", "chair_trim", 0.282, 0, (7, 0, 3, 3, 0, 7, 5)),
    ("blue", "white", 0.254, 0, (7, 1, 3, 2, 6, 0, 0)),
    ("charcoal", "silver", 0.229, -0.18, (7, 5, 5, 5, 5, 5, 7)),
)):
    upright(books, 0.064, 0.20 - (i % 3) * 0.016, height, centers[i],
            color, ink, title, lean)
finish(books.build(), size=(0.75, 0.20, 0.30), max_triangles=3000)
