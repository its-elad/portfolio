import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxel_plants import BARK, cloud, tray
from voxels import Voxels, finish_voxels

new_scene()
MOSSY = ("lime_1", "lime_2", "lime_3", "moss_2")
tree = Voxels(0.007)
tray(tree, 17, 12, 8, ("bark", "bark_dark", "cap_dark"))
tree.tube([(2, 0, 6), (0, 0, 10), (-2, 0, 14)], [3.8, 2.8, 2.2], BARK)
tree.tube([(0, 0, 11), (7, 0, 14), (12, 0, 15)], [1.9, 1.5, 1.2], BARK)
tree.tube([(-1, 0, 12), (-8, 0, 15), (-12, 0, 16)], [1.9, 1.5, 1.2], BARK)
# Three pads that meet in one low, wide canopy.
cloud(tree, (-12, -1, 17), (11, 10, 8), MOSSY)
cloud(tree, (12, 1, 16), (11, 10, 8), MOSSY)
cloud(tree, (0, 0, 19), (13, 12, 9), MOSSY)
finish_voxels("bonsai_small", tree, (0.336, 0.168, 0.196), 7000,
              materials={tone: "M_leaf" for tone in MOSSY})
