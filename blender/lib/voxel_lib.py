"""Basic shapes for building props.

Coordinates are Blender's: x right, y back, z up, in meters. The front of a prop
faces -y. Every shape is placed by its bottom center, in whole-prop coordinates.
"""

from math import cos, sin, tau

import bmesh
import bpy
from mathutils import Euler, Matrix, Vector

import palette

SIDES = {
    "front": Vector((0, -1, 0)),
    "back": Vector((0, 1, 0)),
    "left": Vector((-1, 0, 0)),
    "right": Vector((1, 0, 0)),
    "top": Vector((0, 0, 1)),
    "bottom": Vector((0, 0, -1)),
}

ROUGHNESS = {"M_gloss": 0.35, "M_metal": 0.4}


def new_scene():
    """Start every prop script with this, to drop Blender's default cube, camera and light."""
    bpy.ops.wm.read_factory_settings(use_empty=True)


def _material(name):
    """Preview material. Only its name reaches the website."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    texture = nodes.new("ShaderNodeTexImage")
    texture.image = bpy.data.images.get("palette") or palette.write_png()
    texture.interpolation = "Closest"
    shader = nodes["Principled BSDF"]
    shader.inputs["Roughness"].default_value = ROUGHNESS.get(name, 0.9)
    material.node_tree.links.new(texture.outputs["Color"], shader.inputs["Base Color"])
    return material


class Part:
    """One named node. `origin` is where it turns or hinges.

    `sides` on a shape recolors a side, or removes it when the value is None:
    sides={"front": "red", "bottom": None}
    """

    def __init__(self, name, origin=(0, 0, 0), parent=None):
        self.name = name
        self.origin = Vector(origin)
        self.parent = parent
        self.mesh = bmesh.new()
        self.uv = self.mesh.loops.layers.uv.new("UVMap")
        self.materials = []

    def box(self, size, at, color, material="M_matte", bevel=0.004, sides=None, rotation=None):
        center = Vector(at) + Vector((0, 0, size[2] / 2))
        before = set(self.mesh.faces)
        verts = bmesh.ops.create_cube(
            self.mesh, size=1, matrix=Matrix.LocRotScale(
                center, Euler(rotation) if rotation else None, Vector(size)
            )
        )["verts"]
        edges = {edge for vert in verts for edge in vert.link_edges}
        self._finish_shape(before, edges, color, material, bevel, sides)

    def slab(self, outline, z, height, color, material="M_matte", bevel=0.002):
        """Extrude a counterclockwise XY outline."""
        before = set(self.mesh.faces)
        low, high = ([self.mesh.verts.new((x, y, top)) for x, y in outline]
                     for top in (z, z + height))
        faces = [self.mesh.faces.new(low[::-1]), self.mesh.faces.new(high)]
        for i in range(len(outline)):
            j = (i + 1) % len(outline)
            faces.append(self.mesh.faces.new((low[i], low[j], high[j], high[i])))
        self._finish_shape(before, {edge for face in faces for edge in face.edges},
                           color, material, bevel, None)

    def cylinder(
        self, radius, height, at, color, material="M_matte", bevel=0.004, sides=None, segments=16
    ):
        center = Vector(at) + Vector((0, 0, height / 2))
        before = set(self.mesh.faces)
        verts = bmesh.ops.create_cone(
            self.mesh,
            cap_ends=True,
            segments=segments,
            radius1=radius,
            radius2=radius,
            depth=height,
            matrix=Matrix.Translation(center),
        )["verts"]
        rims = {
            edge
            for vert in verts
            for edge in vert.link_edges
            if abs(edge.verts[0].co.z - edge.verts[1].co.z) < 1e-6
        }
        self._finish_shape(before, rims, color, material, bevel, sides)

    def stud(self, at, color, radius=0.012, material="M_gloss"):
        self.cylinder(
            radius,
            radius * 0.7,
            at,
            color,
            material,
            bevel=radius * 0.12,
            sides={"bottom": None},
            segments=12,
        )

    def ring(self, outer, inner, depth, at, color, *, vertical=False, segments=16):
        before = set(self.mesh.faces)
        loops = []
        for radius, height in ((outer, 0), (outer, depth), (inner, depth), (inner, 0)):
            loop = []
            for i in range(segments):
                angle = tau * i / segments
                x, y = radius * cos(angle), radius * sin(angle)
                offset = (x, -height, y) if vertical else (x, y, height)
                loop.append(self.mesh.verts.new(Vector(at) + Vector(offset)))
            loops.append(loop)
        for a, b in zip(loops, loops[1:] + loops[:1], strict=True):
            for i in range(segments):
                j = (i + 1) % segments
                self.mesh.faces.new((a[i], a[j], b[j], b[i]))
        self._finish_shape(before, (), color, "M_gloss", 0, None)

    def _finish_shape(self, before, edges, color, material, bevel, sides):
        if bevel:
            bmesh.ops.bevel(
                self.mesh, geom=list(edges), offset=bevel, segments=1, profile=0.5, affect="EDGES"
            )
        if material not in self.materials:
            self.materials.append(material)
        slot = self.materials.index(material)

        hidden = []
        for face in [f for f in self.mesh.faces if f not in before]:
            face.normal_update()
            face.material_index = slot
            face_color = color
            for side, side_color in (sides or {}).items():
                if face.normal.dot(SIDES[side]) > 0.99:
                    face_color = side_color
            if face_color is None:
                hidden.append(face)
                continue
            for loop in face.loops:
                loop[self.uv].uv = palette.uv(face_color)
        bmesh.ops.delete(self.mesh, geom=hidden, context="FACES")

    def build(self):
        """Create the node and return it.

        The mesh sits in a child node because compression changes the transform of
        the node that holds the mesh, which would move the hinge of a moving part.
        """
        node = bpy.data.objects.new(self.name, None)
        node.location = self.origin - (self.parent.matrix_world.translation if self.parent else Vector())
        node.parent = self.parent
        bpy.context.scene.collection.objects.link(node)

        bmesh.ops.translate(self.mesh, verts=self.mesh.verts, vec=-self.origin)
        data = bpy.data.meshes.new(f"{self.name}_mesh")
        self.mesh.to_mesh(data)
        self.mesh.free()
        for name in self.materials:
            data.materials.append(_material(name))
        child = bpy.data.objects.new(data.name, data)
        child.parent = node
        bpy.context.scene.collection.objects.link(child)

        bpy.context.view_layer.update()
        return node
