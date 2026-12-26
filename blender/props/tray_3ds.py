import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lib"))

from voxel_lib import new_scene
from voxels import Voxels, finish_voxels

new_scene()
tray = Voxels(0.003)


def plate(half_x, half_y, z0, z1, color, notch, only=lambda dx, dy: True):
    """A slab with stepped corner notches; `only` tests the distance to each edge."""
    for x in range(-half_x, half_x):
        for y in range(-half_y, half_y):
            dx, dy = half_x - abs(x + 0.5), half_y - abs(y + 0.5)
            if not (dx < notch and dy < notch) and only(dx, dy):
                tray.box(x, x + 1, y, y + 1, z0, z1, color)


plate(60, 50, 0, 7, "desk_edge", 4)
plate(58, 48, 7, 13, "oak_light", 7)
plate(60, 50, 7, 17, "furniture_oak", 11, lambda dx, dy: min(dx, dy) < 6)
# Lower blocks step around the inside of each notch.
for x in (-1, 1):
    for y in (-1, 1):
        for dx, dy in ((4, 11), (11, 4), (8, 8)):
            cx, cy = x * (60 - dx - 2.5), y * (50 - dy - 2.5)
            tray.box(cx - 2.5, cx + 2.5, cy - 2.5, cy + 2.5, 7, 15, "desk_edge")
finish_voxels("tray_3ds", tray, (0.36, 0.30, 0.051), 1500, "M_wood")
