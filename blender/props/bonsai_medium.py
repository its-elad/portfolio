import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxel_plants import BARK, cloud, tray
from voxels import Voxels, finish_voxels

new_scene()
PINE = ("pine_1", "pine_2", "pine_3", "pine_4")
tree = Voxels(0.007)
tray(tree, 20, 13, 13, ("tray_tan_1", "tray_tan_2", "tray_tan_3"))
# One trunk that leans left, then turns back under the crown.
tree.tube([(1, 0, 11), (0, 0, 15), (-4, -1, 20), (-4, 0, 25), (-1, 0, 31)],
          [5.0, 3.6, 3.0, 2.7, 1.9], BARK)
for x, y in ((6, 1), (-5, 2), (3, -4), (0, 5)):
    tree.tube([(0, 0, 14), (x, y, 11.5)], [2.4, 1.2], BARK)
tree.tube([(-4, 0, 22), (-9, 0, 24), (-14, -1, 26)], [1.8, 1.4, 1.1], BARK)
tree.tube([(-3, 0, 23), (3, 0, 22), (8, 0, 25), (14, 1, 25)], [1.9, 1.5, 1.4, 1.0], BARK)
cloud(tree, (-17, -1, 26), (9, 8, 8), PINE)
cloud(tree, (17, 1, 23), (10, 8, 8), PINE)
cloud(tree, (1, 0, 31), (14, 11, 11), PINE)
finish_voxels("bonsai_medium", tree, (0.378, 0.182, 0.287), 9000,
              materials={tone: "M_leaf" for tone in PINE})
