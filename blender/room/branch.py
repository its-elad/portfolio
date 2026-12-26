import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from voxel_lib import Part, new_scene
from voxels import Voxels, noise, patches

new_scene()
CELL = 0.011
BARK = patches(("bark", "bark", "bark_dark"), 2)
LEAF = ("sprig_1", "sprig_2", "sprig_2", "sprig_3")

# It comes in behind the door panel (front, -y) and forks inside the opening.
fork = (0, -14, 0)
upper = (2, 16, 17)
lower = (1, 4, -15)
stem = Voxels(CELL)
stem.tube([(-2, -78, -8), (-1, -46, -6), fork], [3.0, 2.6, 2.1], BARK)
stem.tube([fork, (1, 0, 5), (2, 9, 8), upper], [2.0, 1.7, 1.4, 0.9], BARK)
stem.tube([fork, (0, -5, -6), lower], [1.8, 1.4, 0.9], BARK)
stem.tube([(0, -10, 2), (0, -11, 12), (-1, -9, 20)], [1.5, 1.2, 0.9], BARK)


def clump(grid, center, radius, seed):
    """Small flat leaves scattered through a ball, with gaps between them."""
    for i in range(radius * 9):
        x, y, z = ((noise(i, seed, axis, 11) * 2 - 1) * radius for axis in range(3))
        if x * x + y * y + z * z * 1.6 > radius * radius:
            continue
        x, y, z = round(center[0] + x), round(center[1] + y), round(center[2] + z)
        tone = LEAF[min(3, int(noise(i, seed, 5) * 4))]
        long_y = i % 2
        grid.box(x, x + 2 + (not long_y), y, y + 2 + long_y, z, z + 1, tone)


groups = {"leaves_a": (upper, [((2, 16, 18), 8), ((1, 8, 13), 6), ((-1, -9, 22), 8), ((0, -13, 14), 5)]),
          "leaves_b": (lower, [((1, 4, -16), 8), ((0, -3, -11), 5)])}
root = Part("branch").build()
main = Part("branch_main", parent=root)
stem.emit(main, floor_hidden=False)
main.build()
parts = {"branch_main": (0, 0, 0)}
for name, (joint, clumps) in groups.items():
    leaves = Voxels(CELL)
    for seed, (center, radius) in enumerate(clumps):
        clump(leaves, center, radius, seed + len(parts) * 7)
    parts[name] = tuple(value * CELL for value in joint)
    part = Part(name, origin=parts[name], parent=root)
    leaves.emit(part, material="M_leaf", floor_hidden=False)
    part.build()
finish(root, size=(0.198, 1.166, 0.550), max_triangles=5000, bottom_center=False, parts=parts)
