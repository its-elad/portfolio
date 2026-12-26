import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from export import finish
from voxel_lib import Part, new_scene

new_scene()
shelf = Part("shelving")
shelf.box((3.41, 0.39, 0.67), (0, 0.03, 0), "caramel", "M_wood", bevel=0.004,
          sides={"back": None, "bottom": None})
shelf.box((3.43, 0.423, 0.041), (0, 0.011, 0.67), "cabinet_pull", "M_wood",
          bevel=0.004, sides={"back": None})
shelf.box((3.45, 0.45, 0.042), (0, 0, 0.708), "caramel_light", "M_wood",
          bevel=0.006, sides={"back": None})
for i in range(4):
    x = (i - 1.5) * 0.84
    shelf.box((0.818, 0.024, 0.595), (x, -0.175, 0.047), "caramel_dark", "M_wood",
              bevel=0.005, sides={"back": None})
    shelf.box((0.765, 0.009, 0.546), (x, -0.189, 0.071), "cream", bevel=0.002,
              sides={"back": None})
    handle_x = x + (0.331 if i % 2 == 0 else -0.331)
    shelf.box((0.045, 0.030, 0.105), (handle_x, -0.205, 0.312), "shoji_walnut", "M_wood",
              bevel=0.004, sides={"back": None})

for z, depth in ((1.37, 0.36), (1.89, 0.30)):
    shelf.box((3.45, depth, 0.03), (0, (0.45 - depth) / 2, z), "caramel", "M_wood", bevel=0.004,
              sides={"front": "caramel_light", "back": None})
# World x -0.895 and 0.365: after the small plant, and after Frieren.
for x in (-0.87, 0.39):
    shelf.box((0.03, 0.30, 0.49), (x, 0.075, 1.40), "caramel", "M_wood", bevel=0.003,
              sides={"front": "caramel_light", "back": None})

finish(shelf.build(), size=(3.45, 0.45, 1.92), max_triangles=3500)
