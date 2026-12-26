from voxel_lib import Part

PANEL_HEIGHT = 2.0


def panels(root, rows, height, thickness, frame_name):
    frame = Part(frame_name, parent=root)
    paper = Part("paper", parent=root)
    for y, width in rows:
        frame.box((thickness, width, 0.042), (0, y, 0), "caramel", "M_wood", sides={"bottom": None})
        frame.box((thickness, width, 0.047), (0, y, height - 0.047), "caramel", "M_wood")
        frame.box((thickness - 0.014, width - 0.014, 0.375), (0, y, 0.038),
                  "caramel_dark", "M_wood", bevel=0.002)
        bay = (width - 0.058) / 3
        for j in (-1, 0, 1):
            frame.box((0.008, bay - 0.018, 0.327), (thickness / 2 - 0.009, y + j * bay, 0.054),
                      "caramel_light", "M_wood", bevel=0.002, sides={"left": None})
        frame.box((thickness, width - 0.016, 0.036), (0, y, 0.39),
                  "caramel_dark", "M_wood", bevel=0.002)
        for j in range(4):
            offset = (width - 0.034) * (j / 3 - 0.5)
            rail = 0.034 if j in (0, 3) else 0.024
            frame.box((thickness - 0.002, rail, height - 0.086), (0, y + offset, 0.041),
                      "caramel", "M_wood", bevel=0.002)
        for j in range(1, 6):
            z = 0.405 + j * (height - 0.452) / 6
            frame.box((thickness - 0.008, width - 0.018, 0.021), (0, y, z),
                      "caramel", "M_wood", bevel=0.002)
        paper.box((0.008, width - 0.030, height - 0.442), (0, y, 0.401),
                  "shoji_ivory", "M_shoji_paper")
    frame.build()
    paper.build()
