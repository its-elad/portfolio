import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxel_plants import EARTH, slab
from voxels import Voxels, finish_voxels, patches

new_scene()
STONE = patches(("stone_1", "stone_1", "stone_2"), 4)
plant = Voxels(0.005)
# A bowl that rounds in at the foot; the stepped corners make its ribs.
for half, z0, z1, notch, tone in ((7, 0, 2, 4, "stone_3"), (9, 2, 4, 5, "stone_2"), (11, 4, 7, 6, STONE),
                                  (12, 7, 17, 7, STONE)):
    slab(plant, half, half, z0, z1, tone, notch)
slab(plant, 12, 12, 14, 18, "stone_1", 7, wall=2)
slab(plant, 10, 10, 16, 17, EARTH, 5)


def column(cx, cy, radius, z0, z1):
    """Ridges run up the stem: light on the ribs, dark in the grooves."""
    for z in range(z0, z1):
        r = radius - (z == z1 - 1) * 1.2 - (z == z1 - 2) * 0.5
        plant.round("z", (cx, cy), z, z + 1, r, lambda x, y, z:
                    ("cactus_1", "cactus_2", "cactus_3")[(round(x - cx) + round(y - cy)) % 3])


column(0, 0, 4.6, 16, 38)
for z in range(18, 36, 4):
    for x, y, low in ((0, -5, 0), (0, 4, 0), (4, 0, 2), (-5, 0, 2)):
        plant.put(x, y, z + low, "cactus_spine")
for side, low, high in ((-1, 23, 33), (1, 20, 30)):
    plant.tube([(side * 3, 0, low), (side * 8, 0, low)], 1.9, "cactus_2")
    column(side * 8.5, 0, 2.3, low - 1, high)
    plant.put(-9 if side < 0 else 8, -3, high - 4, "cactus_spine")
GREEN = ("cactus_1", "cactus_2", "cactus_3")
finish_voxels("cactus_small", plant, (0.120, 0.120, 0.190), 4000,
              materials={tone: "M_leaf" for tone in GREEN})
