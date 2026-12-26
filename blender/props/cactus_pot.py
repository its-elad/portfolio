import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxel_plants import EARTH, ring, slab
from voxels import Voxels, finish_voxels, patches

new_scene()
CLAY = patches(("clay_1", "clay_2", "clay_1"), 4)
plant = Voxels(0.0065)
slab(plant, 11, 11, 0, 2, "clay_3", 1)
slab(plant, 12, 12, 2, 15, CLAY, 2)
slab(plant, 12, 12, 14, 15, "clay_3", 2)
slab(plant, 14, 14, 15, 22, "clay_1", 2, wall=3)
slab(plant, 14, 14, 15, 16, "clay_2", 2, wall=3)
slab(plant, 11, 11, 15, 20, EARTH)
MINT = ("mint_4", "mint_3", "mint_2", "mint_1")
base = (0, 0, 20)
ring(plant, base, 7, 10.5, 4, MINT[:3], (1.8, 3.2, 2.8), curl=0.4)
ring(plant, base, 6, 8.5, 9, MINT, (1.8, 3.0, 2.6), turn=0.5, curl=0.3)
ring(plant, base, 5, 5.0, 12, MINT, (1.8, 2.8, 2.2), turn=0.2)
ring(plant, base, 2, 1.8, 14, ("mint_4", "mint_3", "lime_2"), (1.6, 2.2, 1.8), turn=0.4)
finish_voxels("cactus_pot", plant, (0.182, 0.182, 0.241), 6000,
              materials={tone: "M_leaf" for tone in MINT})
