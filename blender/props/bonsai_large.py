import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxel_plants import BARK, cloud, tray
from voxels import Voxels, finish_voxels

new_scene()
LIME = ("lime_1", "lime_2", "lime_3", "lime_4")
tree = Voxels(0.008)
tray(tree, 20, 13, 14, ("tray_dark_1", "tray_dark_2", "tray_dark_3"))
# The S: right, then left, then up into the crown.
tree.tube([(-2, 0, 12), (-1, 0, 16), (3, 0, 21), (5, -1, 26), (3, 0, 31), (-2, 0, 35), (-2, 0, 41)],
          [5.0, 3.8, 3.2, 2.9, 2.6, 2.3, 1.8], BARK)
for x, y in ((5, 1), (-8, 2), (1, -4), (-3, 5)):
    tree.tube([(-2, 0, 15), (x, y, 12.5)], [2.4, 1.2], BARK)
tree.tube([(4, 0, 26), (9, 0, 27), (14, 1, 29)], [1.8, 1.5, 1.1], BARK)
tree.tube([(0, 0, 34), (-7, 0, 36), (-13, -1, 38)], [1.8, 1.4, 1.1], BARK)
cloud(tree, (-16, -1, 38), (10, 8, 7), LIME)
cloud(tree, (17, 1, 29), (10, 8, 8), LIME)
cloud(tree, (0, 0, 42), (14, 11, 10), LIME)
finish_voxels("bonsai_large", tree, (0.432, 0.208, 0.416), 9000,
              materials={tone: "M_leaf" for tone in LIME})
