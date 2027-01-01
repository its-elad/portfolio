import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from voxel_lib import Part, new_scene

new_scene()
note = Part("sticky_note")
note.box((0.18, 0.18, 0.004), (0, 0, 0), "sticky_note", bevel=0.0005)
root = note.build()
finish(root, size=(0.18, 0.18, 0.004), max_triangles=100)
