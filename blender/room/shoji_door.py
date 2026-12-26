import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from shoji import PANEL_HEIGHT, panels
from voxel_lib import Part, new_scene

new_scene()
root = Part("shoji_door").build()
panels(root, ((0, 0.72),), PANEL_HEIGHT, 0.04, "frame")
finish(root, size=(0.04, 0.72, PANEL_HEIGHT), max_triangles=1500,
       parts={"frame": (0, 0, 0), "paper": (0, 0, 0)})
