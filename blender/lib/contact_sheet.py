"""One 768 px image with four views.

    front | right
    back  | from above, at the website's camera angle
"""

from math import cos, radians, sin

import bpy
import numpy as np
from mathutils import Vector

VIEW = 384
ANGLE = radians(33)
DIRECTIONS = [
    Vector((0, -1, 0)),
    Vector((1, 0, 0)),
    Vector((0, 1, 0)),
    Vector((cos(ANGLE) * sin(radians(45)), -cos(ANGLE) * cos(radians(45)), sin(ANGLE))),
]


def render(root, path):
    scene = bpy.context.scene
    corners = [
        o.matrix_world @ v.co
        for o in root.children_recursive
        if o.type == "MESH"
        for v in o.data.vertices
    ]
    low = Vector(min(c[i] for c in corners) for i in range(3))
    high = Vector(max(c[i] for c in corners) for i in range(3))
    center, diagonal = (low + high) / 2, (high - low).length

    camera = bpy.data.objects.new("sheet_camera", bpy.data.cameras.new("sheet_camera"))
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = diagonal * 1.05
    camera.data.clip_end = diagonal * 4
    light = bpy.data.objects.new("sheet_light", bpy.data.lights.new("sheet_light", "SUN"))
    light.data.energy = 2
    light.parent = camera
    light.rotation_euler = (radians(-35), radians(-25), 0)
    for o in (camera, light):
        scene.collection.objects.link(o)
    scene.camera = camera

    scene.world = bpy.data.worlds.new("sheet_world")
    scene.world.use_nodes = True
    background = scene.world.node_tree.nodes["Background"]
    background.inputs["Color"].default_value = (0.5, 0.5, 0.5, 1)
    scene.render.resolution_x = scene.render.resolution_y = VIEW
    scene.view_settings.view_transform = "Standard"
    scene.render.image_settings.file_format = "PNG"

    views = []
    for direction in DIRECTIONS:
        camera.location = center + direction * diagonal * 2
        camera.rotation_euler = direction.to_track_quat("Z", "Y").to_euler()
        scene.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)
        view = bpy.data.images.load(str(path), check_existing=False)
        views.append(np.array(view.pixels[:]).reshape(VIEW, VIEW, 4))

    # Blender stores rows bottom to top.
    sheet = np.vstack([np.hstack(views[2:]), np.hstack(views[:2])])
    image = bpy.data.images.new("sheet", VIEW * 2, VIEW * 2)
    image.pixels[:] = sheet.ravel()
    image.filepath_raw = str(path)
    image.file_format = "PNG"
    image.save()
    print(f"SHEET {path}")
