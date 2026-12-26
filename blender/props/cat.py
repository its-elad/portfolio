import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from voxel_lib import Part, new_scene
from voxels import Voxels, noise, patches

new_scene()
CELL = 0.0072
FUR = patches(("fur_1", "fur_1", "fur_2", "fur_2"), 5)
DARK = patches(("stripe", "stripe", "stripe_soft"), 2)


def tabby(x, y, z):
    """Stripes run over the back and break up down the sides."""
    bend = round(1.6 * (noise(0, y // 5, z // 4) - 0.5) + abs(y - 4) * 0.16)
    stripe = (x + bend) % 9 < 2
    gap = z < 14 and noise(x // 9, y // 4, z // 4, 2) > 0.5
    return DARK(x, y, z) if stripe and not gap else FUR(x, y, z)


body = Voxels(CELL)
above = lambda x, y, z: z >= 0
body.ball((-6, 5, 7), (22, 16.5, 16), tabby, above)
body.ball((-13, 4, 6), (15, 16, 14), tabby, above)
body.ball((8, 3, 6), (13, 14, 12), tabby, above)
# White chest and folded paws, with the shadow between them.
body.ball((-4, -10, 6), (10, 9, 10), "cat_white", above)
body.box(-15, 6, -21, -13, 0, 5, "cat_white")
body.box(-14, 5, -22, -21, 1, 4, "cat_white")
body.box(-12, 3, -20, -15, 5, 8, "cat_white")
body.box(-13, 3, -21, -20, 4, 6, "gear_2")
for x in (-11, -7, 1):
    body.box(x, x + 1, -22, -21, 1, 3, "cat_shade")

head = Voxels(CELL)
head.ball((16, -8, 9), (12.5, 10.5, 9), FUR, above)
head.box(6, 26, -17, 0, 3, 14, FUR)
for x0, x1, y0, y1, z0, z1 in ((14, 17, -14, 0, 15, 20), (9, 11, -13, 0, 14, 19), (20, 22, -13, 0, 14, 19),
                              (4, 7, -13, -3, 5, 8), (25, 29, -13, -3, 5, 8), (25, 29, -13, -3, 10, 12)):
    head.paint(x0, x1, y0, y1, z0, z1, DARK)
# The mask: a white blaze widening into the muzzle, closed eyes and a pink nose.
for z, half in ((13, 1), (12, 1), (11, 1), (10, 2), (9, 2)):
    head.box(16 - half, 16 + half, -18, -16, z, z + 1, "cat_white")
head.box(8, 24, -19, -15, 2, 6, "cat_white")
head.box(10, 22, -20, -17, 2, 7, "cat_white")
head.box(12, 20, -20, -16, 6, 9, "cat_white")
head.box(11, 21, -18, -10, 0, 2, "fur_2")
head.box(15, 17, -21, -19, 6, 8, "nose_pink")
head.box(15, 17, -21, -20, 4, 5, "cat_shade")
for x0 in (8, 19):
    head.box(x0, x0 + 5, -18, -16, 9, 11, "eye_line")
    head.box(x0 + 1, x0 + 4, -18, -17, 11, 12, "fur_1")

joints = {"ear_left": (8, -5, 15), "ear_right": (24, -5, 15)}
ears = {}
for name, (x, y, z) in joints.items():
    ear = ears[name] = Voxels(CELL)
    lean = 1 if x > 16 else -1
    for step, half in enumerate((5, 5, 4, 4, 3, 3, 2, 2, 1, 1)):
        middle = x + lean * (step // 3)
        ear.box(middle - half, middle + half, y - 2, y + 2, z + step - 2, z + step - 1, FUR)
        if 1 < step < 8 and half > 1:
            ear.box(middle - half + 1, middle + half - 1, y - 3, y - 2, z + step - 2, z + step - 1,
                    "ear_orange" if name == "ear_right" else "cat_shade")

tail = Voxels(CELL)
path = [(-27, 8, 4), (-29, 0, 4), (-28, -8, 4), (-26, -15, 4), (-22, -20, 3.6), (-17, -23, 3.2)]


def banded(x, y, z):
    along = (y - x) if y > -14 else (-y - x - 28 + (x + 24) * 2)
    return DARK(x, y, z) if along // 4 % 2 else FUR(x, y, z)


tail.tube(path, [4, 4, 4, 4, 3.6, 3], banded)

# Center the whole animal, then hang each part on its joint.
every = Voxels(CELL)
for grid in (body, head, tail, *ears.values()):
    every.add(grid)
offset = every.middle()


def place(point):
    return tuple(offset + CELL * type(offset)(point))


root = Part("cat").build()
body_part = Part("body", parent=root)
body.emit(body_part, offset)
body_node = body_part.build()
parts = {"body": (0, 0, 0), "head": place((14, -8, 5)), "tail": place((-26, 4, 4))}
head_part = Part("head", origin=parts["head"], parent=body_node)
head.emit(head_part, offset)
head_node = head_part.build()
for name, ear in ears.items():
    parts[name] = place(joints[name])
    part = Part(name, origin=parts[name], parent=head_node)
    ear.emit(part, offset, floor_hidden=False)
    part.build()
tail_part = Part("tail", origin=parts["tail"], parent=body_node)
tail.emit(tail_part, offset)
tail_part.build()
finish(root, size=(0.446, 0.338, 0.166), max_triangles=9000, parts=parts)
