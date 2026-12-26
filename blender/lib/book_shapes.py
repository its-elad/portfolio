from math import cos, sin


def upright(part, width, depth, height, x, color, band, rows, lean=0):
    c, s = cos(lean), sin(lean)

    def box(size, at, ink, bevel=0):
        dx, y, z = at
        center = z + size[2] / 2
        part.box(size, (x + dx * c + center * s, y,
                       center * c - dx * s + width / 2 * abs(s) - size[2] / 2),
                 ink, bevel=bevel, rotation=(0, lean, 0) if lean else None)

    cover = min(0.003, width * 0.12)
    box((width - cover, depth - 0.003, height - 0.002), (0, 0.001, 0.001), "white")
    for sign in (-1, 1):
        box((cover, depth, height), (sign * (width - cover) / 2, 0, 0), color, 0.0008)
    box((width - cover, 0.003, height - 0.002), (0, -depth / 2 + 0.0015, 0.001), color, 0.0004)

    pixel = min(width * 0.18, height * 0.033)
    for row, pattern in enumerate(reversed(rows)):
        for col in range(3):
            if pattern & (1 << col):
                box((pixel, 0.0008, pixel), ((col - 1) * pixel, -depth / 2,
                                            height * 0.29 + row * pixel), band)
    for ratio, span in ((0.09, 0.62), (0.77, 0.74)):
        box((width * span, 0.0008, pixel), (0, -depth / 2, height * ratio), band)
