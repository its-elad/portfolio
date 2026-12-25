"""Voxel grids: fill integer cells, then turn the visible faces into few large quads.

Cell axes match Blender's: x right, y back, z up, so the front faces -y. Ranges are half
open: box(0, 3, ...) fills cells 0, 1 and 2. A color is a palette name, a tuple of names
to mix cell by cell, or a function of (x, y, z).
"""

from math import ceil, floor, sqrt

from mathutils import Vector

import palette


def noise(x, y, z, seed=0):
    """Repeatable number from 0 to 1 for a cell."""
    n = (x * 73856093) ^ (y * 19349663) ^ (z * 83492791) ^ (seed * 2654435761)
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 0x10000


def pick(color, x, y, z):
    if callable(color):
        color = color(x, y, z)
    if isinstance(color, tuple):
        color = color[int(noise(x, y, z) * len(color))]
    return color


def patches(colors, size=3):
    """Mix colors in clumps instead of single cells."""
    return lambda x, y, z: colors[int(noise(x // size, y // size, z // size, 7) * len(colors))]


class Voxels:
    def __init__(self, cell):
        self.cell = cell
        self.cells = {}

    def put(self, x, y, z, color):
        color = pick(color, x, y, z)
        if color is None:
            self.cells.pop((x, y, z), None)
        else:
            self.cells[x, y, z] = color

    def box(self, x0, x1, y0, y1, z0, z1, color):
        for x in range(round(x0), round(x1)):
            for y in range(round(y0), round(y1)):
                for z in range(round(z0), round(z1)):
                    self.put(x, y, z, color)

    def ball(self, center, radii, color, only=None):
        """An ellipsoid. `only` is a test of (x, y, z) that a cell must pass."""
        (cx, cy, cz), (rx, ry, rz) = center, radii
        for x in range(floor(cx - rx), ceil(cx + rx) + 1):
            for y in range(floor(cy - ry), ceil(cy + ry) + 1):
                for z in range(floor(cz - rz), ceil(cz + rz) + 1):
                    if (((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2
                            + ((z + 0.5 - cz) / rz) ** 2) <= 1 and (not only or only(x, y, z)):
                        self.put(x, y, z, color)

    def round(self, axis, center, start, stop, radius, color, end_radius=None, inner=0):
        """A cylinder, cone or ring along "x", "y" or "z". `center` is on the other two axes."""
        a, b = center
        last = radius if end_radius is None else end_radius
        for step in range(round(start), round(stop)):
            r = radius + (last - radius) * (step - start) / max(stop - start - 1, 1)
            for i in range(floor(a - r), ceil(a + r) + 1):
                for j in range(floor(b - r), ceil(b + r) + 1):
                    if inner <= sqrt((i + 0.5 - a) ** 2 + (j + 0.5 - b) ** 2) <= r:
                        at = {"x": (step, i, j), "y": (i, step, j), "z": (i, j, step)}[axis]
                        self.put(*at, color)

    def tube(self, points, radii, color):
        """Balls along a path; `radii` is one radius or one per point."""
        if not isinstance(radii, (tuple, list)):
            radii = [radii] * len(points)
        for (a, ra), (b, rb) in zip(zip(points, radii), list(zip(points, radii))[1:]):
            a, b = Vector(a), Vector(b)
            steps = max(1, ceil((b - a).length * 1.5))
            for i in range(steps + 1):
                p, r = a.lerp(b, i / steps), ra + (rb - ra) * i / steps
                self.ball(p, (r, r, r), color)

    def sprite(self, rows, left, top, depth, colors, face="front", mirror=False):
        """Pixel art, one letter per cell. Unlisted letters leave the cell alone.

        `left` and `depth` are the x and y of a front or back sprite, or the y and x of a
        left or right one. A "top" sprite lies flat: `top` is the y of its far row, and
        `depth` its z.
        """
        for row, line in enumerate(rows):
            for column, letter in enumerate(line[::-1] if mirror else line):
                if letter not in colors:
                    continue
                at = {"front": (left + column, depth, top - row),
                      "back": (left + column, depth, top - row),
                      "left": (depth, left + column, top - row),
                      "right": (depth, left + column, top - row),
                      "top": (left + column, top - row, depth)}[face]
                self.put(*at, colors[letter])

    def paint(self, x0, x1, y0, y1, z0, z1, color):
        """Recolor cells that are already filled."""
        for at in list(self.cells):
            if x0 <= at[0] < x1 and y0 <= at[1] < y1 and z0 <= at[2] < z1:
                self.put(*at, color)

    def add(self, other, dx=0, dy=0, dz=0):
        for (x, y, z), color in other.cells.items():
            self.cells[x + dx, y + dy, z + dz] = color

    def bounds(self):
        return [(min(at[i] for at in self.cells), max(at[i] for at in self.cells) + 1) for i in range(3)]

    def middle(self):
        """The offset in meters that puts the bottom center at the origin."""
        (x0, x1), (y0, y1), (z0, _) = self.bounds()
        return Vector((-(x0 + x1) / 2, -(y0 + y1) / 2, -z0)) * self.cell

    def size(self):
        return tuple((high - low) * self.cell for low, high in self.bounds())

    def emit(self, part, at=(0, 0, 0), material="M_matte", materials=None, floor_hidden=True):
        """Add the outside faces to a Part. `materials` maps some colors to other materials."""
        lowest = min(z for _, _, z in self.cells)
        planes = {}
        for (x, y, z), color in self.cells.items():
            for axis, step in ((0, -1), (0, 1), (1, -1), (1, 1), (2, -1), (2, 1)):
                near = [x, y, z]
                near[axis] += step
                if tuple(near) in self.cells or (floor_hidden and axis == 2 and step < 0 and z == lowest):
                    continue
                position = (x, y, z)
                u, v = ((1, 2), (2, 0), (0, 1))[axis]
                plane = position[axis] + (step > 0)
                planes.setdefault((axis, step, plane), {})[position[u], position[v]] = color
        for (axis, step, plane), faces in planes.items():
            while faces:
                (u, v), color = min(faces.items())
                wide = 1
                while faces.get((u, v + wide)) == color:
                    wide += 1
                tall = 1
                while all(faces.get((u + tall, v + i)) == color for i in range(wide)):
                    tall += 1
                for i in range(tall):
                    for j in range(wide):
                        del faces[u + i, v + j]
                self._quad(part, at, axis, step, plane, (u, u + tall), (v, v + wide), color,
                           (materials or {}).get(color, material))

    def _quad(self, part, at, axis, step, plane, us, vs, color, material):
        corners = [(us[0], vs[0]), (us[1], vs[0]), (us[1], vs[1]), (us[0], vs[1])]
        verts = []
        for u, v in corners[:: step]:
            point = [0, 0, 0]
            point[axis] = plane
            point[(axis + 1) % 3], point[(axis + 2) % 3] = u, v
            verts.append(part.mesh.verts.new(Vector(at) + Vector(point) * self.cell))
        face = part.mesh.faces.new(verts)
        if material not in part.materials:
            part.materials.append(material)
        face.material_index = part.materials.index(material)
        for loop in face.loops:
            loop[part.uv].uv = palette.uv(color)


def finish_voxels(name, voxels, size, max_triangles, material="M_matte", materials=None):
    """Finish a model that is one grid."""
    from export import finish
    from voxel_lib import Part

    part = Part(name)
    voxels.emit(part, voxels.middle(), material, materials)
    finish(part.build(), size=size, max_triangles=max_triangles)
