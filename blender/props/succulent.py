import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxel_plants import EARTH, ring, slab
from voxels import Voxels, finish_voxels, patches

new_scene()
plant = Voxels(0.0065)
slab(plant, 13, 13, 0, 1, "taupe_3", 2)
slab(plant, 14, 14, 1, 15, patches(("taupe_2", "taupe_2", "taupe_3"), 4), 2)
slab(plant, 14, 14, 14, 15, "taupe_3", 2)
slab(plant, 16, 16, 15, 22, patches(("taupe_1", "taupe_1", "taupe_2"), 5), 2, wall=3)
slab(plant, 13, 13, 15, 21, EARTH)
ALOE = ("aloe_4", "aloe_3", "aloe_2", "aloe_1")
base = (0, 0, 21)
# Overlapping flat leaves, wide at the bottom and folding in toward the crown.
ring(plant, base, 9, 15, 3, ALOE[:3], (2.0, 3.6, 2.4), curl=0.6)
ring(plant, base, 8, 12, 7, ALOE, (2.0, 3.4, 2.0), turn=0.5, curl=0.4)
ring(plant, base, 6, 7.5, 9, ALOE, (2.0, 3.0, 1.8), turn=0.2, curl=0.2)
ring(plant, base, 4, 4, 11, ALOE, (2.0, 2.6, 1.6), turn=0.5)
plant.ball((0, 0, 32), (2.4, 2.4, 3), "aloe_1")
finish_voxels("succulent", plant, (0.227, 0.234, 0.228), 6000,
              materials={tone: "M_leaf" for tone in ALOE})
