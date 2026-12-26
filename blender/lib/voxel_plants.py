"""Voxel pots, leaves and bonsai canopies."""

from math import cos, pi, sin, sqrt

from voxels import noise, patches

EARTH = ("earth_1", "earth_2", "earth_1", "earth_3")
BARK = patches(("bark", "bark", "bark_dark"), 2)


def slab(grid, half_x, half_y, z0, z1, color, notch=0, wall=None):
    """A centered plate with stepped corners. `wall` keeps only a rim that wide."""
    for x in range(-half_x, half_x):
        for y in range(-half_y, half_y):
            dx, dy = half_x - abs(x + 0.5), half_y - abs(y + 0.5)
            if dx + dy > notch and (wall is None or min(dx, dy) < wall or dx + dy < notch + wall):
                grid.box(x, x + 1, y, y + 1, z0, z1, color)


def leaf(grid, base, angle, reach, rise, colors, thick, curl=0):
    """A fleshy leaf from the middle outward, light on top with a darker edge below."""
    x, y, z = base
    steps = 16
    for rim in (True, False):
        for i in range(steps + 1):
            t = i / steps
            low, high, start = (thick[0], thick[1], 0) if t < 0.5 else (thick[1], thick[2], 0.5)
            r = low + (high - low) * (t - start) * 2
            tone = min(int(t * len(colors)), len(colors) - 1)
            at = (x + cos(angle) * reach * t, y + sin(angle) * reach * t, z + rise * t ** (1 + curl))
            if rim:
                grid.ball(at, (r, r, r), colors[max(tone - 1, 0)])
            else:
                grid.ball((at[0], at[1], at[2] + 1), (max(r - 1, 0.8), max(r - 1, 0.8), r), colors[tone])


def ring(grid, base, count, reach, rise, colors, thick, turn=0, curl=0, lift=2):
    """Leaves in a circle. `lift` is how much their heights differ."""
    for i in range(count):
        vary = noise(i, count, round(reach * 7)) - 0.5
        leaf(grid, base, (i + turn) * 2 * pi / count, reach * (1 + 0.12 * vary),
             rise + lift * vary, colors, thick, curl)


def cloud(grid, center, radii, tones):
    """One foliage pad: flat terraces that step in toward a small top. Tones run light to dark."""
    (cx, cy, cz), (rx, ry, rz) = center, radii
    bottom, layers = round(cz - rz * 0.35), max(3, round(rz * 1.35 / 2))
    for layer in range(layers):
        # The lowest terrace is undercut; the second is the widest.
        scale = 0.80 if layer == 0 else 1 - 0.72 * ((layer - 1) / (layers - 1)) ** 1.25
        for x in range(round(cx - rx) - 1, round(cx + rx) + 2):
            for y in range(round(cy - ry) - 1, round(cy + ry) + 2):
                across = sqrt(((x // 2 * 2 + 1 - cx) / rx) ** 2 + ((y // 2 * 2 + 1 - cy) / ry) ** 2)
                if across > scale * (0.92 + 0.14 * noise(x // 3, y // 3, layer, 5)):
                    continue
                shade = (layers - 1 - layer) / (layers - 1) * 2.4 + noise(x // 3, y // 3, layer, 3) * 1.2
                tone = tones[min(int(shade), 3)]
                grid.box(x, x + 1, y, y + 1, bottom + layer * 2, bottom + layer * 2 + 2, tone)


def tray(grid, half_x, half_y, height, tones):
    """A bonsai tray on four stepped feet. Tones run light to dark."""
    light, middle, dark = tones
    for x in (-1, 1):
        for y in (-1, 1):
            cx, cy = x * (half_x - 8), y * (half_y - 5)
            grid.box(cx - 4, cx + 4, cy - 3, cy + 3, 0, 2, dark)
    slab(grid, half_x - 3, half_y - 3, 2, 4, dark, 3)
    slab(grid, half_x - 2, half_y - 2, 3, height - 3, middle, 3)
    slab(grid, half_x - 2, half_y - 2, height - 4, height - 3, dark, 3)
    slab(grid, half_x, half_y, height - 3, height, light, 3, wall=3)
    slab(grid, half_x - 3, half_y - 3, height - 3, height - 1, EARTH, 2)
    for x in range(-half_x + 4, half_x - 4):
        for y in range(-half_y + 4, half_y - 4):
            if noise(x // 2, y // 2, 1) > 0.76:
                grid.put(x, y, height - 1, ("moss_1", "moss_2")[(x // 2 + y // 2) % 2])
