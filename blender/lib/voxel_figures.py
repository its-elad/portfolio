def figure_base(fig):
    fig.box(-19, 19, -18, 18, 0, 4, "base_black")
    fig.box(-19, 19, -18, 18, 3, 4, "base_black_2")
    for x in range(-17, 17, 5):
        for y in range(-16, 16, 5):
            fig.box(x, x + 3, y, y + 3, 4, 5, "base_black")
    fig.box(-12, 12, -10, 10, 4, 5, "gear_2")
    for x in (-19, 15):
        fig.box(x, x + 4, -10, 10, 4, 8, lambda x, y, z: "gear_2" if z == 6 else "base_black_2")
