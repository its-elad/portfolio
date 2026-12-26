import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxel_plants import EARTH, ring, slab
from voxels import Voxels, finish_voxels, patches

new_scene()
BLUSH = patches(("blush_1", "blush_1", "blush_2"), 4)
plant = Voxels(0.005)
slab(plant, 8, 8, 0, 2, "blush_3", 3)
slab(plant, 9, 9, 1, 3, "blush_2", 3)
slab(plant, 10, 10, 3, 14, BLUSH, 4)
slab(plant, 10, 10, 13, 14, "blush_3", 4)
slab(plant, 12, 12, 14, 20, "blush_1", 4, wall=3)
slab(plant, 9, 9, 14, 19, EARTH)
ALOE = ("aloe_4", "aloe_3", "aloe_2", "aloe_1")
base = (0, 0, 18)
# Narrow spikes that curve up to a point.
ring(plant, base, 7, 10.5, 5, ALOE[:3], (1.7, 1.9, 1.0), curl=0.9)
ring(plant, base, 6, 9.5, 12, ALOE, (1.6, 1.9, 1.0), turn=0.5, curl=0.8, lift=5)
ring(plant, base, 5, 6.0, 16, ALOE, (1.6, 1.9, 1.0), turn=0.2, curl=0.5, lift=5)
ring(plant, base, 1, 0, 19, ALOE, (1.6, 1.8, 1.0), lift=0)
finish_voxels("plant_small", plant, (0.120, 0.120, 0.190), 6000,
              materials={tone: "M_leaf" for tone in ALOE})
