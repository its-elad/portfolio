import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from shoji import PANEL_HEIGHT, panels
from voxel_lib import Part, new_scene

new_scene()
root = Part("shoji_fixed").build()
# End inside the front plaster jamb, not on its exposed cut face.
panels(root, ((1.36875, 0.8625), (0.50625, 0.8625),
              (-0.8925, 0.605), (-1.4575, 0.525)), PANEL_HEIGHT, 0.06, "frames")
finish(root, size=(0.06, 3.52, PANEL_HEIGHT), max_triangles=4000, bottom_center=False,
       parts={"frames": (0, 0, 0), "paper": (0, 0, 0)})
