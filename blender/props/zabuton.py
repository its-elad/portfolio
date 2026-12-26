import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxels import Voxels, finish_voxels

new_scene()
cushion = Voxels(0.005)


def plate(half, z0, z1, color, notch=0):
    for x in range(-half, half):
        for y in range(-half, half):
            if min(half - abs(x + 0.5), half - abs(y + 0.5)) > 0 and not (
                    half - abs(x + 0.5) < notch and half - abs(y + 0.5) < notch):
                cushion.box(x, x + 1, y, y + 1, z0, z1, color)


plate(48, 0, 4, "cushion_3", 6)
plate(49, 2, 8, "cushion_2", 8)
plate(46, 8, 10, "cushion_3", 5)
plate(46, 10, 13, "cushion_1", 5)
plate(43, 13, 16, "cushion_1", 3)
plate(43, 13, 14, "cushion_2", 3)


def weave(x, y, z):
    if x % 4 == 0:
        return "weave_2"
    return ("weave_1", "cushion_weave")[(x // 4 + y // 3) % 2]


cushion.box(-37, 37, -37, 37, 15, 16, weave)
for x in (-50, 41):
    for y in (-50, 41):
        cushion.box(x, x + 9, y, y + 9, 0, 10,
                    lambda x, y, z: "corner_gold_2" if z % 4 == 3 else "corner_gold_1")
finish_voxels("zabuton", cushion, (0.50, 0.50, 0.08), 6000)
