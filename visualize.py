import random
from PIL import Image, ImageDraw, ImageFont

import util


def draw_base(n, wallLR, wallUD, step, show=True, save="output.png"):
    img = Image.new("RGB", (30 * 2 + n * 40, 30 * 2 + n * 40), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    for i in range(n):
        for j in range(n):
            draw.rectangle(
                ((30 + i * 40, 30 + j * 40), (70 + i * 40, 70 + j * 40)),
                fill=None,
                outline=(128, 128, 128),
                width=1,
            )

    for y, line in enumerate(wallLR):
        for x, wall in enumerate(line):
            if wall == 3:
                continue
            elif wall == 0:
                draw.line(
                    ((30 + x * 40, 30 + y * 40), (30 + x * 40, 70 + y * 40)),
                    (0, 0, 0),
                    width=5,
                )
            if wall & 0b0010:
                draw.line(
                    ((30 + x * 40, 30 + y * 40), (30 + x * 40, 70 + y * 40)),
                    (0, 0, 0),
                    width=2,
                )
                draw.polygon(
                    (
                        (30 + x * 40, 50 + y * 40),
                        (35 + x * 40, 55 + y * 40),
                        (35 + x * 40, 45 + y * 40),
                    ),
                    (0, 0, 0),
                )
            if wall & 0b0001:
                draw.line(
                    ((30 + x * 40, 30 + y * 40), (30 + x * 40, 70 + y * 40)),
                    (0, 0, 0),
                    width=2,
                )
                draw.polygon(
                    (
                        (30 + x * 40, 50 + y * 40),
                        (25 + x * 40, 55 + y * 40),
                        (25 + x * 40, 45 + y * 40),
                    ),
                    (0, 0, 0),
                )
            if wall & 0b1000:
                draw.line(
                    ((30 + x * 40, 30 + y * 40), (30 + x * 40, 70 + y * 40)),
                    (0, 0, 0),
                    width=2,
                )
                for i in range(5):
                    draw.line(
                        (
                            (30 + x * 40, 38 + y * 40 + i * 8),
                            (35 + x * 40, 30 + y * 40 + i * 8),
                        ),
                        (0, 0, 0),
                        width=1,
                    )
            if wall & 0b0100:
                draw.line(
                    ((30 + x * 40, 30 + y * 40), (30 + x * 40, 70 + y * 40)),
                    (0, 0, 0),
                    width=2,
                )
                for i in range(5):
                    draw.line(
                        (
                            (30 + x * 40, 38 + y * 40 + i * 8),
                            (25 + x * 40, 30 + y * 40 + i * 8),
                        ),
                        (0, 0, 0),
                        width=1,
                    )

    for y, line in enumerate(wallUD):
        for x, wall in enumerate(line):
            if wall == 3:
                continue
            elif wall == 0:
                draw.line(
                    ((30 + x * 40, 30 + y * 40), (70 + x * 40, 30 + y * 40)),
                    (0, 0, 0),
                    width=5,
                )
            if wall & 0b0010:
                draw.line(
                    ((30 + x * 40, 30 + y * 40), (70 + x * 40, 30 + y * 40)),
                    (0, 0, 0),
                    width=2,
                )
                draw.polygon(
                    (
                        (50 + x * 40, 30 + y * 40),
                        (55 + x * 40, 35 + y * 40),
                        (45 + x * 40, 35 + y * 40),
                    ),
                    (0, 0, 0),
                )
            if wall & 0b0001:
                draw.line(
                    ((30 + x * 40, 30 + y * 40), (70 + x * 40, 30 + y * 40)),
                    (0, 0, 0),
                    width=2,
                )
                draw.polygon(
                    (
                        (50 + x * 40, 30 + y * 40),
                        (55 + x * 40, 25 + y * 40),
                        (45 + x * 40, 25 + y * 40),
                    ),
                    (0, 0, 0),
                )
            if wall & 0b1000:
                draw.line(
                    ((30 + x * 40, 30 + y * 40), (70 + x * 40, 30 + y * 40)),
                    (0, 0, 0),
                    width=2,
                )
                for i in range(5):
                    draw.line(
                        (
                            (38 + i * 8 + x * 40, 30 + y * 40),
                            (30 + i * 8 + x * 40, 35 + y * 40),
                        ),
                        (0, 0, 0),
                        width=1,
                    )
            if wall & 0b0100:
                draw.line(
                    ((30 + x * 40, 30 + y * 40), (70 + x * 40, 30 + y * 40)),
                    (0, 0, 0),
                    width=2,
                )
                for i in range(5):
                    draw.line(
                        (
                            (38 + i * 8 + x * 40, 30 + y * 40),
                            (30 + i * 8 + x * 40, 25 + y * 40),
                        ),
                        (0, 0, 0),
                        width=1,
                    )

    font = ImageFont.truetype("LXGWWenKaiGB-Regular.ttf", 30)

    for y, line in enumerate(step):
        for x, s in enumerate(line):
            w, h = (lambda x1, y1, x2, y2: (x2 + x1, y2 + y1))(*font.getbbox(str(s)))
            draw.text(
                (50 + x * 40 - w / 2, 50 + y * 40 - h / 2),
                str(s),
                (0, 0, 0),
                font=font,
                align="center",
            )

    if show:
        img.show()

    if save:
        img.save(save)

    return img


def example_draw(n=10):
    draw_base(
        n,
        [
            [
                random.choice(
                    [0b0000, 0b0000, 0b0011, 0b0011, 0b1000, 0b0100, 0b0010, 0b0001]
                )
                for _ in range(n + 1)
            ]
            for _ in range(n)
        ],
        [
            [
                random.choice(
                    [0b0000, 0b0000, 0b0011, 0b0011, 0b1000, 0b0100, 0b0010, 0b0001]
                )
                for _ in range(n)
            ]
            for _ in range(n + 1)
        ],
        [[random.randint(0, 9) for _ in range(n)] for _ in range(n)],
        save=None,
    )


def draw_tree(base, tree, color):
    draw = ImageDraw.Draw(base)

    def yield_line(tree):
        for sub in tree[1]:
            yield (tree[0], sub[0])
            yield from yield_line(sub)

    for line in yield_line(tree):
        draw.line(
            (
                (50 + line[0][0] * 40, 50 + line[0][1] * 40),
                (50 + line[1][0] * 40, 50 + line[1][1] * 40),
            ),
            color,
            width=1,
        )


def draw_answer(base, answer, color):
    draw = ImageDraw.Draw(base)

    def yield_line(answer):
        yield (answer[0], answer[1])
        if len(answer) > 2:
            yield from yield_line(answer[1:])

    for line in yield_line(answer):
        draw.line(
            (
                (50 + line[0][0] * 40, 50 + line[0][1] * 40),
                (50 + line[1][0] * 40, 50 + line[1][1] * 40),
            ),
            color,
            width=2,
        )


def dye_area(base, area, color, d):
    draw = ImageDraw.Draw(base)

    def yield_area(area):
        for sub in area:
            if len(sub) == 2 and isinstance(sub[0], int) and isinstance(sub[1], int):
                yield sub
            else:
                yield from yield_area(sub)

    for area in yield_area(area):
        draw.rectangle(
            (
                (40 + area[0] * 40 + d, 40 + area[1] * 40 + d),
                (60 + area[0] * 40 + d, 60 + area[1] * 40 + d),
            ),
            fill=None,
            outline=color,
        )


def draw_base_3d(n, l, wallLR, wallUD, ladder, step, show=True, save="output.png"):
    img = Image.new(
        "RGB", (30 * 2 + n * 40, 30 * (l + 1) + l * n * 40), (255, 255, 255)
    )
    draw = ImageDraw.Draw(img)
    for k in range(l):
        for i in range(n):
            for j in range(n):
                draw.rectangle(
                    (
                        (30 + i * 40, 30 + (30 + n * 40) * k + j * 40),
                        (70 + i * 40, 70 + (30 + n * 40) * k + j * 40),
                    ),
                    fill=None,
                    outline=(128, 128, 128),
                    width=1,
                )

    for z, plane in enumerate(wallLR):
        for y, line in enumerate(plane):
            for x, wall in enumerate(line):
                if wall == 3:
                    continue
                elif wall == 0:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (30 + x * 40, 70 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=5,
                    )
                if wall & 0b0010:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (30 + x * 40, 70 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    draw.polygon(
                        (
                            (30 + x * 40, 50 + (30 + n * 40) * z + y * 40),
                            (35 + x * 40, 55 + (30 + n * 40) * z + y * 40),
                            (35 + x * 40, 45 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                    )
                if wall & 0b0001:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (30 + x * 40, 70 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    draw.polygon(
                        (
                            (30 + x * 40, 50 + (30 + n * 40) * z + y * 40),
                            (25 + x * 40, 55 + (30 + n * 40) * z + y * 40),
                            (25 + x * 40, 45 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                    )
                if wall & 0b1000:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (30 + x * 40, 70 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    for i in range(5):
                        draw.line(
                            (
                                (30 + x * 40, 38 + (30 + n * 40) * z + y * 40 + i * 8),
                                (35 + x * 40, 30 + (30 + n * 40) * z + y * 40 + i * 8),
                            ),
                            (0, 0, 0),
                            width=1,
                        )
                if wall & 0b0100:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (30 + x * 40, 70 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    for i in range(5):
                        draw.line(
                            (
                                (30 + x * 40, 38 + (30 + n * 40) * z + y * 40 + i * 8),
                                (25 + x * 40, 30 + (30 + n * 40) * z + y * 40 + i * 8),
                            ),
                            (0, 0, 0),
                            width=1,
                        )

    for z, plane in enumerate(wallUD):
        for y, line in enumerate(plane):
            for x, wall in enumerate(line):
                if wall == 3:
                    continue
                elif wall == 0:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (70 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=5,
                    )
                if wall & 0b0010:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (70 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    draw.polygon(
                        (
                            (50 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (55 + x * 40, 35 + (30 + n * 40) * z + y * 40),
                            (45 + x * 40, 35 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                    )
                if wall & 0b0001:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (70 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    draw.polygon(
                        (
                            (50 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (55 + x * 40, 25 + (30 + n * 40) * z + y * 40),
                            (45 + x * 40, 25 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                    )
                if wall & 0b1000:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (70 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    for i in range(5):
                        draw.line(
                            (
                                (38 + i * 8 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                                (30 + i * 8 + x * 40, 35 + (30 + n * 40) * z + y * 40),
                            ),
                            (0, 0, 0),
                            width=1,
                        )
                if wall & 0b0100:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (70 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    for i in range(5):
                        draw.line(
                            (
                                (38 + i * 8 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                                (30 + i * 8 + x * 40, 25 + (30 + n * 40) * z + y * 40),
                            ),
                            (0, 0, 0),
                            width=1,
                        )

    font = ImageFont.truetype("LXGWWenKaiGB-Regular.ttf", 30)

    for z, plane in enumerate(step):
        for y, line in enumerate(plane):
            for x, s in enumerate(line):
                w, h = (lambda x1, y1, x2, y2: (x2 + x1, y2 + y1))(
                    *font.getbbox(str(s))
                )
                draw.text(
                    (50 + x * 40 - w / 2, 50 + (30 + n * 40) * z + y * 40 - h / 2),
                    str(s),
                    (0, 0, 0),
                    font=font,
                    align="center",
                )

    for z, plane in enumerate(ladder):
        for y, line in enumerate(plane):
            for x, connected in enumerate(line):
                if connected:
                    draw.line(
                        (
                            (35 + 40 * x, 60 + (30 + n * 40) * z + 40 * y),
                            (40 + 40 * x, 65 + (30 + n * 40) * z + 40 * y),
                            (45 + 40 * x, 60 + (30 + n * 40) * z + 40 * y),
                        ),
                        "red",
                        2,
                        "curve",
                    )

                    draw.line(
                        (
                            (55 + 40 * x, 40 + (30 + n * 40) * (z + 1) + 40 * y),
                            (60 + 40 * x, 35 + (30 + n * 40) * (z + 1) + 40 * y),
                            (65 + 40 * x, 40 + (30 + n * 40) * (z + 1) + 40 * y),
                        ),
                        "green",
                        2,
                        "curve",
                    )

    if show:
        img.show()

    if save:
        img.save(save)

    return img


def example_draw_3d(n, l):
    draw_base_3d(
        n,
        l,
        [
            [
                [
                    random.choice(
                        [0b0000, 0b0000, 0b0011, 0b0011, 0b1000, 0b0100, 0b0010, 0b0001]
                    )
                    for _ in range(n + 1)
                ]
                for _ in range(n)
            ]
            for _ in range(l)
        ],
        [
            [
                [
                    random.choice(
                        [0b0000, 0b0000, 0b0011, 0b0011, 0b1000, 0b0100, 0b0010, 0b0001]
                    )
                    for _ in range(n)
                ]
                for _ in range(n + 1)
            ]
            for _ in range(l)
        ],
        [
            [[random.choice([True, False]) for _ in range(n)] for _ in range(n)]
            for _ in range(l)
        ],
        [
            [[random.randint(0, 9) for _ in range(n)] for _ in range(n)]
            for _ in range(l)
        ],
        save=None,
    )


def draw_tree_3d(n, base, tree, color):
    draw = ImageDraw.Draw(base)

    def yield_line(tree):
        for sub in tree[1]:
            yield (tree[0], sub[0])
            yield from yield_line(sub)

    for line in yield_line(tree):
        if line[0][2] != line[1][2]:
            continue
        draw.line(
            (
                (
                    50 + line[0][0] * 40,
                    50 + line[0][1] * 40 + (30 + 40 * n) * line[0][2],
                ),
                (
                    50 + line[1][0] * 40,
                    50 + line[1][1] * 40 + (30 + 40 * n) * line[1][2],
                ),
            ),
            color,
            width=1,
        )


def draw_answer_3d(n, base, answer, color):
    draw = ImageDraw.Draw(base)

    def yield_line(answer):
        yield (answer[0], answer[1])
        if len(answer) > 2:
            yield from yield_line(answer[1:])

    for line in yield_line(answer):
        if line[0][2] != line[1][2]:
            continue
        draw.line(
            (
                (
                    50 + line[0][0] * 40,
                    50 + line[0][1] * 40 + (30 + 40 * n) * line[0][2],
                ),
                (
                    50 + line[1][0] * 40,
                    50 + line[1][1] * 40 + (30 + 40 * n) * line[1][2],
                ),
            ),
            color,
            width=2,
        )


def dye_area_3d(n, base, area, color, d):
    draw = ImageDraw.Draw(base)

    def yield_area(area):
        for sub in area:
            if (
                len(sub) == 3
                and isinstance(sub[0], int)
                and isinstance(sub[1], int)
                and isinstance(sub[2], int)
            ):
                yield sub
            else:
                yield from yield_area(sub)

    for area in yield_area(area):
        draw.rectangle(
            (
                (
                    40 + area[0] * 40 + d,
                    40 + area[1] * 40 + d + (30 + 40 * n) * area[2],
                ),
                (
                    60 + area[0] * 40 + d,
                    60 + area[1] * 40 + d + (30 + 40 * n) * area[2],
                ),
            ),
            fill=None,
            outline=color,
        )


def draw_base_3d_with_magic_port(
    n, l, wallLR, wallUD, ladder, magic, step, show=True, save="output.png"
):
    img = Image.new(
        "RGB", (30 * 2 + n * 40, 30 * (l + 1) + l * n * 40), (255, 255, 255)
    )
    draw = ImageDraw.Draw(img)
    for k in range(l):
        for i in range(n):
            for j in range(n):
                draw.rectangle(
                    (
                        (30 + i * 40, 30 + (30 + n * 40) * k + j * 40),
                        (70 + i * 40, 70 + (30 + n * 40) * k + j * 40),
                    ),
                    fill=None,
                    outline=(128, 128, 128),
                    width=1,
                )

    for z, plane in enumerate(wallLR):
        for y, line in enumerate(plane):
            for x, wall in enumerate(line):
                if wall == 3:
                    continue
                elif wall == 0:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (30 + x * 40, 70 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=5,
                    )
                if wall & 0b0010:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (30 + x * 40, 70 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    draw.polygon(
                        (
                            (30 + x * 40, 50 + (30 + n * 40) * z + y * 40),
                            (35 + x * 40, 55 + (30 + n * 40) * z + y * 40),
                            (35 + x * 40, 45 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                    )
                if wall & 0b0001:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (30 + x * 40, 70 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    draw.polygon(
                        (
                            (30 + x * 40, 50 + (30 + n * 40) * z + y * 40),
                            (25 + x * 40, 55 + (30 + n * 40) * z + y * 40),
                            (25 + x * 40, 45 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                    )
                if wall & 0b1000:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (30 + x * 40, 70 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    for i in range(5):
                        draw.line(
                            (
                                (30 + x * 40, 38 + (30 + n * 40) * z + y * 40 + i * 8),
                                (35 + x * 40, 30 + (30 + n * 40) * z + y * 40 + i * 8),
                            ),
                            (0, 0, 0),
                            width=1,
                        )
                if wall & 0b0100:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (30 + x * 40, 70 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    for i in range(5):
                        draw.line(
                            (
                                (30 + x * 40, 38 + (30 + n * 40) * z + y * 40 + i * 8),
                                (25 + x * 40, 30 + (30 + n * 40) * z + y * 40 + i * 8),
                            ),
                            (0, 0, 0),
                            width=1,
                        )

    for z, plane in enumerate(wallUD):
        for y, line in enumerate(plane):
            for x, wall in enumerate(line):
                if wall == 3:
                    continue
                elif wall == 0:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (70 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=5,
                    )
                if wall & 0b0010:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (70 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    draw.polygon(
                        (
                            (50 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (55 + x * 40, 35 + (30 + n * 40) * z + y * 40),
                            (45 + x * 40, 35 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                    )
                if wall & 0b0001:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (70 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    draw.polygon(
                        (
                            (50 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (55 + x * 40, 25 + (30 + n * 40) * z + y * 40),
                            (45 + x * 40, 25 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                    )
                if wall & 0b1000:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (70 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    for i in range(5):
                        draw.line(
                            (
                                (38 + i * 8 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                                (30 + i * 8 + x * 40, 35 + (30 + n * 40) * z + y * 40),
                            ),
                            (0, 0, 0),
                            width=1,
                        )
                if wall & 0b0100:
                    draw.line(
                        (
                            (30 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                            (70 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                        ),
                        (0, 0, 0),
                        width=2,
                    )
                    for i in range(5):
                        draw.line(
                            (
                                (38 + i * 8 + x * 40, 30 + (30 + n * 40) * z + y * 40),
                                (30 + i * 8 + x * 40, 25 + (30 + n * 40) * z + y * 40),
                            ),
                            (0, 0, 0),
                            width=1,
                        )

    for (port_type, color), ports in magic.items():
        for x, y, z in ports:
            if port_type == 1:
                draw.polygon(
                    [
                        (50 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (40 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                    ],
                    fill=color,
                )
            elif port_type == 2:
                draw.polygon(
                    [
                        (50 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                        (40 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                    ],
                    fill=color,
                )
            elif port_type == 3:
                draw.polygon(
                    [
                        (60 + x * 40, 50 + (30 + 40 * n) * z + 40 * y),
                        (40 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (40 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                    ],
                    fill=color,
                )
            elif port_type == 4:
                draw.polygon(
                    [
                        (40 + x * 40, 50 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                    ],
                    fill=color,
                )
            elif port_type == 5:
                draw.polygon(
                    [
                        (40 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (40 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                    ],
                    fill=color,
                )
            elif port_type == 6:
                draw.polygon(
                    [
                        (40 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (40 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                    ],
                    fill=color,
                )
            elif port_type == 7:
                draw.polygon(
                    [
                        (50 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 50 + (30 + 40 * n) * z + 40 * y),
                        (50 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                        (40 + x * 40, 50 + (30 + 40 * n) * z + 40 * y),
                    ],
                    fill=color,
                )
            elif port_type == 8:
                draw.polygon(
                    [
                        (50 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 50 + (30 + 40 * n) * z + 40 * y),
                        (55 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                        (45 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                        (40 + x * 40, 50 + (30 + 40 * n) * z + 40 * y),
                    ],
                    fill=color,
                )
            elif port_type == 9:
                draw.circle(
                    (50 + x * 40, 50 + (30 + 40 * n) * z + 40 * y), 10, fill=color
                )
            elif port_type == 10:
                draw.polygon(
                    [
                        (50 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (40 + x * 40, 55 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 55 + (30 + 40 * n) * z + 40 * y),
                    ],
                    fill=color,
                )
                draw.polygon(
                    [
                        (50 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                        (40 + x * 40, 45 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 45 + (30 + 40 * n) * z + 40 * y),
                    ],
                    fill=color,
                )
            elif port_type == 11:
                draw.polygon(
                    [
                        (40 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (50 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (50 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                    ],
                    fill=color,
                )
                draw.polygon(
                    [
                        (60 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 50 + (30 + 40 * n) * z + 40 * y),
                        (40 + x * 40, 50 + (30 + 40 * n) * z + 40 * y),
                        (40 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                    ],
                    fill=color,
                )
            elif port_type == 12:
                draw.polygon(
                    [
                        (40 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (40 + x * 40, 50 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 50 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                    ],
                    fill=color,
                )
                draw.polygon(
                    [
                        (40 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                        (50 + x * 40, 60 + (30 + 40 * n) * z + 40 * y),
                        (50 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                        (60 + x * 40, 40 + (30 + 40 * n) * z + 40 * y),
                    ],
                    fill=color,
                )

    font = ImageFont.truetype("LXGWWenKaiGB-Regular.ttf", 30)

    for z, plane in enumerate(step):
        for y, line in enumerate(plane):
            for x, s in enumerate(line):
                w, h = (lambda x1, y1, x2, y2: (x2 + x1, y2 + y1))(
                    *font.getbbox(str(s))
                )
                draw.text(
                    (50 + x * 40 - w / 2, 50 + (30 + n * 40) * z + y * 40 - h / 2),
                    str(s),
                    (0, 0, 0),
                    font=font,
                    align="center",
                )

    for z, plane in enumerate(ladder):
        for y, line in enumerate(plane):
            for x, connected in enumerate(line):
                if connected:
                    draw.line(
                        (
                            (35 + 40 * x, 60 + (30 + n * 40) * z + 40 * y),
                            (40 + 40 * x, 65 + (30 + n * 40) * z + 40 * y),
                            (45 + 40 * x, 60 + (30 + n * 40) * z + 40 * y),
                        ),
                        "red",
                        2,
                        "curve",
                    )

                    draw.line(
                        (
                            (55 + 40 * x, 40 + (30 + n * 40) * (z + 1) + 40 * y),
                            (60 + 40 * x, 35 + (30 + n * 40) * (z + 1) + 40 * y),
                            (65 + 40 * x, 40 + (30 + n * 40) * (z + 1) + 40 * y),
                        ),
                        "green",
                        2,
                        "curve",
                    )

    if show:
        img.show()

    if save:
        img.save(save)

    return img


def example_draw_3d_with_magic_port(n, l):
    all_node = [(x, y, z) for x in range(n) for y in range(n) for z in range(l)]
    random.shuffle(all_node)
    all_port_type = [
        (t + 1, c)
        for t in range(12)
        for c in ["pink", "skyblue", "yellowgreen", "orange", "mediumpurple"]
    ]
    random.shuffle(all_port_type)
    all_port_type = all_port_type[: len(all_node)]
    nodes_per_port = len(all_node) / len(all_port_type)
    magic = {}
    for i, pt in enumerate(all_port_type):
        magic[pt] = all_node[int(i * nodes_per_port) : int((i + 1) * nodes_per_port)]
    draw_base_3d_with_magic_port(
        n,
        l,
        [
            [
                [
                    random.choice(
                        [0b0000, 0b0000, 0b0011, 0b0011, 0b1000, 0b0100, 0b0010, 0b0001]
                    )
                    for _ in range(n + 1)
                ]
                for _ in range(n)
            ]
            for _ in range(l)
        ],
        [
            [
                [
                    random.choice(
                        [0b0000, 0b0000, 0b0011, 0b0011, 0b1000, 0b0100, 0b0010, 0b0001]
                    )
                    for _ in range(n)
                ]
                for _ in range(n + 1)
            ]
            for _ in range(l)
        ],
        [
            [[random.choice([True, False]) for _ in range(n)] for _ in range(n)]
            for _ in range(l)
        ],
        magic,
        [
            [[random.randint(0, 9) for _ in range(n)] for _ in range(n)]
            for _ in range(l)
        ],
        save=None,
    )


def draw_base_4d_with_magic_port(
    n, l, c, wallLR, wallUD, ladder, tunnel, magic, step, show=True, save="output.png"
):
    img = Image.new(
        "RGB", (30 * (c + 1) + c * n * 40, 30 * (l + 1) + l * n * 40), (255, 255, 255)
    )
    draw = ImageDraw.Draw(img)
    for t in range(c):
        for k in range(l):
            for i in range(n):
                for j in range(n):
                    draw.rectangle(
                        (
                            (
                                30 + (30 + n * 40) * t + i * 40,
                                30 + (30 + n * 40) * k + j * 40,
                            ),
                            (
                                70 + (30 + n * 40) * t + i * 40,
                                70 + (30 + n * 40) * k + j * 40,
                            ),
                        ),
                        fill=None,
                        outline=(128, 128, 128),
                        width=1,
                    )

    for w, column in enumerate(wallLR):
        for z, plane in enumerate(column):
            for y, line in enumerate(plane):
                for x, wall in enumerate(line):
                    if wall == 3:
                        continue
                    elif wall == 0:
                        draw.line(
                            (
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    70 + (30 + n * 40) * z + y * 40,
                                ),
                            ),
                            (0, 0, 0),
                            width=5,
                        )
                    if wall & 0b0010:
                        draw.line(
                            (
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    70 + (30 + n * 40) * z + y * 40,
                                ),
                            ),
                            (0, 0, 0),
                            width=2,
                        )
                        draw.polygon(
                            (
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    50 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    35 + (30 + n * 40) * w + x * 40,
                                    55 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    35 + (30 + n * 40) * w + x * 40,
                                    45 + (30 + n * 40) * z + y * 40,
                                ),
                            ),
                            (0, 0, 0),
                        )
                    if wall & 0b0001:
                        draw.line(
                            (
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    70 + (30 + n * 40) * z + y * 40,
                                ),
                            ),
                            (0, 0, 0),
                            width=2,
                        )
                        draw.polygon(
                            (
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    50 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    25 + (30 + n * 40) * w + x * 40,
                                    55 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    25 + (30 + n * 40) * w + x * 40,
                                    45 + (30 + n * 40) * z + y * 40,
                                ),
                            ),
                            (0, 0, 0),
                        )
                    if wall & 0b1000:
                        draw.line(
                            (
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    70 + (30 + n * 40) * z + y * 40,
                                ),
                            ),
                            (0, 0, 0),
                            width=2,
                        )
                        for i in range(5):
                            draw.line(
                                (
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        38 + (30 + n * 40) * z + y * 40 + i * 8,
                                    ),
                                    (
                                        35 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40 + i * 8,
                                    ),
                                ),
                                (0, 0, 0),
                                width=1,
                            )
                    if wall & 0b0100:
                        draw.line(
                            (
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    70 + (30 + n * 40) * z + y * 40,
                                ),
                            ),
                            (0, 0, 0),
                            width=2,
                        )
                        for i in range(5):
                            draw.line(
                                (
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        38 + (30 + n * 40) * z + y * 40 + i * 8,
                                    ),
                                    (
                                        25 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40 + i * 8,
                                    ),
                                ),
                                (0, 0, 0),
                                width=1,
                            )

    for w, column in enumerate(wallUD):
        for z, plane in enumerate(column):
            for y, line in enumerate(plane):
                for x, wall in enumerate(line):
                    if wall == 3:
                        continue
                    elif wall == 0:
                        draw.line(
                            (
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    70 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                            ),
                            (0, 0, 0),
                            width=5,
                        )
                    if wall & 0b0010:
                        draw.line(
                            (
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    70 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                            ),
                            (0, 0, 0),
                            width=2,
                        )
                        draw.polygon(
                            (
                                (
                                    50 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    55 + (30 + n * 40) * w + x * 40,
                                    35 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    45 + (30 + n * 40) * w + x * 40,
                                    35 + (30 + n * 40) * z + y * 40,
                                ),
                            ),
                            (0, 0, 0),
                        )
                    if wall & 0b0001:
                        draw.line(
                            (
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    70 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                            ),
                            (0, 0, 0),
                            width=2,
                        )
                        draw.polygon(
                            (
                                (
                                    50 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    55 + (30 + n * 40) * w + x * 40,
                                    25 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    45 + (30 + n * 40) * w + x * 40,
                                    25 + (30 + n * 40) * z + y * 40,
                                ),
                            ),
                            (0, 0, 0),
                        )
                    if wall & 0b1000:
                        draw.line(
                            (
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    70 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                            ),
                            (0, 0, 0),
                            width=2,
                        )
                        for i in range(5):
                            draw.line(
                                (
                                    (
                                        38 + (30 + n * 40) * w + i * 8 + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        30 + (30 + n * 40) * w + i * 8 + x * 40,
                                        35 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                                width=1,
                            )
                    if wall & 0b0100:
                        draw.line(
                            (
                                (
                                    30 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                                (
                                    70 + (30 + n * 40) * w + x * 40,
                                    30 + (30 + n * 40) * z + y * 40,
                                ),
                            ),
                            (0, 0, 0),
                            width=2,
                        )
                        for i in range(5):
                            draw.line(
                                (
                                    (
                                        38 + (30 + n * 40) * w + i * 8 + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        30 + (30 + n * 40) * w + i * 8 + x * 40,
                                        25 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                                width=1,
                            )

    for (port_type, color), ports in magic.items():
        for x, y, z, w in ports:
            if port_type == 1:
                draw.polygon(
                    [
                        (
                            50 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                    ],
                    fill=color,
                )
            elif port_type == 2:
                draw.polygon(
                    [
                        (
                            50 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                    ],
                    fill=color,
                )
            elif port_type == 3:
                draw.polygon(
                    [
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            50 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                    ],
                    fill=color,
                )
            elif port_type == 4:
                draw.polygon(
                    [
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            50 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                    ],
                    fill=color,
                )
            elif port_type == 5:
                draw.polygon(
                    [
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                    ],
                    fill=color,
                )
            elif port_type == 6:
                draw.polygon(
                    [
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                    ],
                    fill=color,
                )
            elif port_type == 7:
                draw.polygon(
                    [
                        (
                            50 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            50 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            50 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            50 + (30 + 40 * n) * z + 40 * y,
                        ),
                    ],
                    fill=color,
                )
            elif port_type == 8:
                draw.polygon(
                    [
                        (
                            50 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            50 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            55 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            45 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            50 + (30 + 40 * n) * z + 40 * y,
                        ),
                    ],
                    fill=color,
                )
            elif port_type == 9:
                draw.circle(
                    (50 + (30 + n * 40) * w + x * 40, 50 + (30 + 40 * n) * z + 40 * y),
                    10,
                    fill=color,
                )
            elif port_type == 10:
                draw.polygon(
                    [
                        (
                            50 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            55 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            55 + (30 + 40 * n) * z + 40 * y,
                        ),
                    ],
                    fill=color,
                )
                draw.polygon(
                    [
                        (
                            50 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            45 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            45 + (30 + 40 * n) * z + 40 * y,
                        ),
                    ],
                    fill=color,
                )
            elif port_type == 11:
                draw.polygon(
                    [
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            50 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            50 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                    ],
                    fill=color,
                )
                draw.polygon(
                    [
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            50 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            50 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                    ],
                    fill=color,
                )
            elif port_type == 12:
                draw.polygon(
                    [
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            50 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            50 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                    ],
                    fill=color,
                )
                draw.polygon(
                    [
                        (
                            40 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            50 + (30 + n * 40) * w + x * 40,
                            60 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            50 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                        (
                            60 + (30 + n * 40) * w + x * 40,
                            40 + (30 + 40 * n) * z + 40 * y,
                        ),
                    ],
                    fill=color,
                )

    font = ImageFont.truetype("LXGWWenKaiGB-Regular.ttf", 30)

    for wi, column in enumerate(step):
        for z, plane in enumerate(column):
            for y, line in enumerate(plane):
                for x, s in enumerate(line):
                    w, h = (lambda x1, y1, x2, y2: (x2 + x1, y2 + y1))(
                        *font.getbbox(str(s))
                    )
                    draw.text(
                        (
                            50 + (30 + n * 40) * wi + x * 40 - w / 2,
                            50 + (30 + n * 40) * z + y * 40 - h / 2,
                        ),
                        str(s),
                        (0, 0, 0),
                        font=font,
                        align="center",
                    )

    for w, column in enumerate(ladder):
        for z, plane in enumerate(column):
            for y, line in enumerate(plane):
                for x, connected in enumerate(line):
                    if connected:
                        draw.line(
                            (
                                (
                                    35 + (30 + n * 40) * w + 40 * x,
                                    60 + (30 + n * 40) * z + 40 * y,
                                ),
                                (
                                    40 + (30 + n * 40) * w + 40 * x,
                                    65 + (30 + n * 40) * z + 40 * y,
                                ),
                                (
                                    45 + (30 + n * 40) * w + 40 * x,
                                    60 + (30 + n * 40) * z + 40 * y,
                                ),
                            ),
                            "red",
                            2,
                            "curve",
                        )

                        draw.line(
                            (
                                (
                                    55 + (30 + n * 40) * w + 40 * x,
                                    40 + (30 + n * 40) * (z + 1) + 40 * y,
                                ),
                                (
                                    60 + (30 + n * 40) * w + 40 * x,
                                    35 + (30 + n * 40) * (z + 1) + 40 * y,
                                ),
                                (
                                    65 + (30 + n * 40) * w + 40 * x,
                                    40 + (30 + n * 40) * (z + 1) + 40 * y,
                                ),
                            ),
                            "green",
                            2,
                            "curve",
                        )

    for w, column in enumerate(tunnel):
        for z, plane in enumerate(column):
            for y, line in enumerate(plane):
                for x, connected in enumerate(line):
                    if connected:
                        draw.line(
                            (
                                (
                                    60 + (30 + n * 40) * w + 40 * x,
                                    55 + (30 + n * 40) * z + 40 * y,
                                ),
                                (
                                    65 + (30 + n * 40) * w + 40 * x,
                                    60 + (30 + n * 40) * z + 40 * y,
                                ),
                                (
                                    60 + (30 + n * 40) * w + 40 * x,
                                    65 + (30 + n * 40) * z + 40 * y,
                                ),
                            ),
                            "blue",
                            2,
                            "curve",
                        )

                        draw.line(
                            (
                                (
                                    40 + (30 + n * 40) * (w + 1) + 40 * x,
                                    35 + (30 + n * 40) * z + 40 * y,
                                ),
                                (
                                    35 + (30 + n * 40) * (w + 1) + 40 * x,
                                    40 + (30 + n * 40) * z + 40 * y,
                                ),
                                (
                                    40 + (30 + n * 40) * (w + 1) + 40 * x,
                                    45 + (30 + n * 40) * z + 40 * y,
                                ),
                            ),
                            "orange",
                            2,
                            "curve",
                        )

    if show:
        img.show()

    if save:
        img.save(save)

    return img


def draw_base_4d(
    n, l, c, wallLR, wallUD, ladder, tunnel, step, show=True, save="output.png"
):
    return draw_base_4d_with_magic_port(
        n, l, c, wallLR, wallUD, ladder, tunnel, {}, step, show=show, save=save
    )


def example_draw_4d_with_magic_port(n, l, c):
    all_node = [
        (x, y, z, w)
        for x in range(n)
        for y in range(n)
        for z in range(l)
        for w in range(c)
    ]
    random.shuffle(all_node)
    all_port_type = [
        (t + 1, c)
        for t in range(12)
        for c in ["pink", "skyblue", "yellowgreen", "orange", "mediumpurple"]
    ]
    random.shuffle(all_port_type)
    all_port_type = all_port_type[: len(all_node)]
    nodes_per_port = len(all_node) / len(all_port_type)
    magic = {}
    for i, pt in enumerate(all_port_type):
        magic[pt] = all_node[int(i * nodes_per_port) : int((i + 1) * nodes_per_port)]
    draw_base_4d_with_magic_port(
        n,
        l,
        c,
        [
            [
                [
                    [
                        random.choice(
                            [
                                0b0000,
                                0b0000,
                                0b0011,
                                0b0011,
                                0b1000,
                                0b0100,
                                0b0010,
                                0b0001,
                            ]
                        )
                        for _ in range(n + 1)
                    ]
                    for _ in range(n)
                ]
                for _ in range(l)
            ]
            for _ in range(c)
        ],
        [
            [
                [
                    [
                        random.choice(
                            [
                                0b0000,
                                0b0000,
                                0b0011,
                                0b0011,
                                0b1000,
                                0b0100,
                                0b0010,
                                0b0001,
                            ]
                        )
                        for _ in range(n)
                    ]
                    for _ in range(n + 1)
                ]
                for _ in range(l)
            ]
            for _ in range(c)
        ],
        [
            [
                [[random.choice([True, False]) for _ in range(n)] for _ in range(n)]
                for _ in range(l - 1)
            ]
            for _ in range(c)
        ],
        [
            [
                [[random.choice([True, False]) for _ in range(n)] for _ in range(n)]
                for _ in range(l)
            ]
            for _ in range(c - 1)
        ],
        magic,
        [
            [
                [[random.randint(0, 9) for _ in range(n)] for _ in range(n)]
                for _ in range(l)
            ]
            for _ in range(c)
        ],
        save=None,
    )

def draw_tree_4d(n, base, tree, color):
    draw = ImageDraw.Draw(base)

    def yield_line(tree):
        for sub in tree[1]:
            yield (tree[0], sub[0])
            yield from yield_line(sub)

    for line in yield_line(tree):
        if line[0][2:] != line[1][2:]:
            continue
        draw.line(
            (
                (
                    50 + line[0][0] * 40 + (30 + 40 * n) * line[0][3],
                    50 + line[0][1] * 40 + (30 + 40 * n) * line[0][2],
                ),
                (
                    50 + line[1][0] * 40 + (30 + 40 * n) * line[1][3],
                    50 + line[1][1] * 40 + (30 + 40 * n) * line[1][2],
                ),
            ),
            color,
            width=1,
        )


def draw_answer_4d(n, base, answer, color):
    draw = ImageDraw.Draw(base)

    def yield_line(answer):
        yield (answer[0], answer[1])
        if len(answer) > 2:
            yield from yield_line(answer[1:])

    for line in yield_line(answer):
        if line[0][2:] != line[1][2:]:
            continue
        draw.line(
            (
                (
                    50 + line[0][0] * 40 + (30 + 40 * n) * line[0][3],
                    50 + line[0][1] * 40 + (30 + 40 * n) * line[0][2],
                ),
                (
                    50 + line[1][0] * 40 + (30 + 40 * n) * line[1][3],
                    50 + line[1][1] * 40 + (30 + 40 * n) * line[1][2],
                ),
            ),
            color,
            width=2,
        )


def dye_area_4d(n, base, area, color, d):
    draw = ImageDraw.Draw(base)

    def yield_area(area):
        for sub in area:
            if (
                len(sub) == 4
                and all(map(lambda x: isinstance(x, int), sub))
            ):
                yield sub
            else:
                yield from yield_area(sub)

    for area in yield_area(area):
        draw.rectangle(
            (
                (
                    40 + area[0] * 40 + d + (30 + 40 * n) * area[3],
                    40 + area[1] * 40 + d + (30 + 40 * n) * area[2],
                ),
                (
                    60 + area[0] * 40 + d + (30 + 40 * n) * area[3],
                    60 + area[1] * 40 + d + (30 + 40 * n) * area[2],
                ),
            ),
            fill=None,
            outline=color,
        )

def draw_base_5d_with_magic_port(
    n, l, c, p, wallLRs, wallUDs, ladders, tunnels, transport, magic, steps, save="output.png"
):
    imgs = []
    for pi, wallLR, wallUD, ladder, tunnel, step in [(pi, wallLRs[pi], wallUDs[pi], ladders[pi], tunnels[pi], steps[pi]) for pi in range(p)]:
        img = Image.new(
            "RGB", (30 * (c + 1) + c * n * 40, 30 * (l + 1) + l * n * 40), (255, 255, 255)
        )
        imgs.append(img)
        draw = ImageDraw.Draw(img)
        for t in range(c):
            for k in range(l):
                for i in range(n):
                    for j in range(n):
                        draw.rectangle(
                            (
                                (
                                    30 + (30 + n * 40) * t + i * 40,
                                    30 + (30 + n * 40) * k + j * 40,
                                ),
                                (
                                    70 + (30 + n * 40) * t + i * 40,
                                    70 + (30 + n * 40) * k + j * 40,
                                ),
                            ),
                            fill=None,
                            outline=(128, 128, 128),
                            width=1,
                        )
        
        if pi != 0:
            for w, column in enumerate(transport[pi-1]):
                for z, plane in enumerate(column):
                    for y, line in enumerate(plane):
                        for x, connected in enumerate(line):
                            if connected:
                                draw.circle((50+(30+n*40)*w+x*40, 50+(30+n*40)*z+y*40), 18, outline='aquamarine', width=4)
        if pi != p-1:
            for w, column in enumerate(transport[pi]):
                for z, plane in enumerate(column):
                    for y, line in enumerate(plane):
                        for x, connected in enumerate(line):
                            if connected:
                                draw.line(((30+(30+n*40)*w+x*40, 30+(30+n*40)*z+y*40), (70+(30+n*40)*w+x*40, 70+(30+n*40)*z+y*40)), 'hotpink', 4)
                                draw.line(((30+(30+n*40)*w+x*40, 70+(30+n*40)*z+y*40), (70+(30+n*40)*w+x*40, 30+(30+n*40)*z+y*40)), 'hotpink', 4)

        for w, column in enumerate(wallLR):
            for z, plane in enumerate(column):
                for y, line in enumerate(plane):
                    for x, wall in enumerate(line):
                        if wall == 3:
                            continue
                        elif wall == 0:
                            draw.line(
                                (
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        70 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                                width=5,
                            )
                        if wall & 0b0010:
                            draw.line(
                                (
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        70 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                                width=2,
                            )
                            draw.polygon(
                                (
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        50 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        35 + (30 + n * 40) * w + x * 40,
                                        55 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        35 + (30 + n * 40) * w + x * 40,
                                        45 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                            )
                        if wall & 0b0001:
                            draw.line(
                                (
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        70 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                                width=2,
                            )
                            draw.polygon(
                                (
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        50 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        25 + (30 + n * 40) * w + x * 40,
                                        55 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        25 + (30 + n * 40) * w + x * 40,
                                        45 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                            )
                        if wall & 0b1000:
                            draw.line(
                                (
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        70 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                                width=2,
                            )
                            for i in range(5):
                                draw.line(
                                    (
                                        (
                                            30 + (30 + n * 40) * w + x * 40,
                                            38 + (30 + n * 40) * z + y * 40 + i * 8,
                                        ),
                                        (
                                            35 + (30 + n * 40) * w + x * 40,
                                            30 + (30 + n * 40) * z + y * 40 + i * 8,
                                        ),
                                    ),
                                    (0, 0, 0),
                                    width=1,
                                )
                        if wall & 0b0100:
                            draw.line(
                                (
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        70 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                                width=2,
                            )
                            for i in range(5):
                                draw.line(
                                    (
                                        (
                                            30 + (30 + n * 40) * w + x * 40,
                                            38 + (30 + n * 40) * z + y * 40 + i * 8,
                                        ),
                                        (
                                            25 + (30 + n * 40) * w + x * 40,
                                            30 + (30 + n * 40) * z + y * 40 + i * 8,
                                        ),
                                    ),
                                    (0, 0, 0),
                                    width=1,
                                )

        for w, column in enumerate(wallUD):
            for z, plane in enumerate(column):
                for y, line in enumerate(plane):
                    for x, wall in enumerate(line):
                        if wall == 3:
                            continue
                        elif wall == 0:
                            draw.line(
                                (
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        70 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                                width=5,
                            )
                        if wall & 0b0010:
                            draw.line(
                                (
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        70 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                                width=2,
                            )
                            draw.polygon(
                                (
                                    (
                                        50 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        55 + (30 + n * 40) * w + x * 40,
                                        35 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        45 + (30 + n * 40) * w + x * 40,
                                        35 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                            )
                        if wall & 0b0001:
                            draw.line(
                                (
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        70 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                                width=2,
                            )
                            draw.polygon(
                                (
                                    (
                                        50 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        55 + (30 + n * 40) * w + x * 40,
                                        25 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        45 + (30 + n * 40) * w + x * 40,
                                        25 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                            )
                        if wall & 0b1000:
                            draw.line(
                                (
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        70 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                                width=2,
                            )
                            for i in range(5):
                                draw.line(
                                    (
                                        (
                                            38 + (30 + n * 40) * w + i * 8 + x * 40,
                                            30 + (30 + n * 40) * z + y * 40,
                                        ),
                                        (
                                            30 + (30 + n * 40) * w + i * 8 + x * 40,
                                            35 + (30 + n * 40) * z + y * 40,
                                        ),
                                    ),
                                    (0, 0, 0),
                                    width=1,
                                )
                        if wall & 0b0100:
                            draw.line(
                                (
                                    (
                                        30 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                    (
                                        70 + (30 + n * 40) * w + x * 40,
                                        30 + (30 + n * 40) * z + y * 40,
                                    ),
                                ),
                                (0, 0, 0),
                                width=2,
                            )
                            for i in range(5):
                                draw.line(
                                    (
                                        (
                                            38 + (30 + n * 40) * w + i * 8 + x * 40,
                                            30 + (30 + n * 40) * z + y * 40,
                                        ),
                                        (
                                            30 + (30 + n * 40) * w + i * 8 + x * 40,
                                            25 + (30 + n * 40) * z + y * 40,
                                        ),
                                    ),
                                    (0, 0, 0),
                                    width=1,
                                )

        for (port_type, color), ports in magic.items():
            for x, y, z, w in map(lambda x: x[:4], filter(lambda x: x[4] == pi, ports)):
                if port_type == 1:
                    draw.polygon(
                        [
                            (
                                50 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                        ],
                        fill=color,
                    )
                elif port_type == 2:
                    draw.polygon(
                        [
                            (
                                50 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                        ],
                        fill=color,
                    )
                elif port_type == 3:
                    draw.polygon(
                        [
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                50 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                        ],
                        fill=color,
                    )
                elif port_type == 4:
                    draw.polygon(
                        [
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                50 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                        ],
                        fill=color,
                    )
                elif port_type == 5:
                    draw.polygon(
                        [
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                        ],
                        fill=color,
                    )
                elif port_type == 6:
                    draw.polygon(
                        [
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                        ],
                        fill=color,
                    )
                elif port_type == 7:
                    draw.polygon(
                        [
                            (
                                50 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                50 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                50 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                50 + (30 + 40 * n) * z + 40 * y,
                            ),
                        ],
                        fill=color,
                    )
                elif port_type == 8:
                    draw.polygon(
                        [
                            (
                                50 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                50 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                55 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                45 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                50 + (30 + 40 * n) * z + 40 * y,
                            ),
                        ],
                        fill=color,
                    )
                elif port_type == 9:
                    draw.circle(
                        (50 + (30 + n * 40) * w + x * 40, 50 + (30 + 40 * n) * z + 40 * y),
                        10,
                        fill=color,
                    )
                elif port_type == 10:
                    draw.polygon(
                        [
                            (
                                50 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                55 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                55 + (30 + 40 * n) * z + 40 * y,
                            ),
                        ],
                        fill=color,
                    )
                    draw.polygon(
                        [
                            (
                                50 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                45 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                45 + (30 + 40 * n) * z + 40 * y,
                            ),
                        ],
                        fill=color,
                    )
                elif port_type == 11:
                    draw.polygon(
                        [
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                50 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                50 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                        ],
                        fill=color,
                    )
                    draw.polygon(
                        [
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                50 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                50 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                        ],
                        fill=color,
                    )
                elif port_type == 12:
                    draw.polygon(
                        [
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                50 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                50 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                        ],
                        fill=color,
                    )
                    draw.polygon(
                        [
                            (
                                40 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                50 + (30 + n * 40) * w + x * 40,
                                60 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                50 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                            (
                                60 + (30 + n * 40) * w + x * 40,
                                40 + (30 + 40 * n) * z + 40 * y,
                            ),
                        ],
                        fill=color,
                    )

        font = ImageFont.truetype("LXGWWenKaiGB-Regular.ttf", 30)

        for wi, column in enumerate(step):
            for z, plane in enumerate(column):
                for y, line in enumerate(plane):
                    for x, s in enumerate(line):
                        w, h = (lambda x1, y1, x2, y2: (x2 + x1, y2 + y1))(
                            *font.getbbox(str(s))
                        )
                        draw.text(
                            (
                                50 + (30 + n * 40) * wi + x * 40 - w / 2,
                                50 + (30 + n * 40) * z + y * 40 - h / 2,
                            ),
                            str(s),
                            (0, 0, 0),
                            font=font,
                            align="center",
                        )

        for w, column in enumerate(ladder):
            for z, plane in enumerate(column):
                for y, line in enumerate(plane):
                    for x, connected in enumerate(line):
                        if connected:
                            draw.line(
                                (
                                    (
                                        35 + (30 + n * 40) * w + 40 * x,
                                        60 + (30 + n * 40) * z + 40 * y,
                                    ),
                                    (
                                        40 + (30 + n * 40) * w + 40 * x,
                                        65 + (30 + n * 40) * z + 40 * y,
                                    ),
                                    (
                                        45 + (30 + n * 40) * w + 40 * x,
                                        60 + (30 + n * 40) * z + 40 * y,
                                    ),
                                ),
                                "red",
                                2,
                                "curve",
                            )

                            draw.line(
                                (
                                    (
                                        55 + (30 + n * 40) * w + 40 * x,
                                        40 + (30 + n * 40) * (z + 1) + 40 * y,
                                    ),
                                    (
                                        60 + (30 + n * 40) * w + 40 * x,
                                        35 + (30 + n * 40) * (z + 1) + 40 * y,
                                    ),
                                    (
                                        65 + (30 + n * 40) * w + 40 * x,
                                        40 + (30 + n * 40) * (z + 1) + 40 * y,
                                    ),
                                ),
                                "green",
                                2,
                                "curve",
                            )

        for w, column in enumerate(tunnel):
            for z, plane in enumerate(column):
                for y, line in enumerate(plane):
                    for x, connected in enumerate(line):
                        if connected:
                            draw.line(
                                (
                                    (
                                        60 + (30 + n * 40) * w + 40 * x,
                                        55 + (30 + n * 40) * z + 40 * y,
                                    ),
                                    (
                                        65 + (30 + n * 40) * w + 40 * x,
                                        60 + (30 + n * 40) * z + 40 * y,
                                    ),
                                    (
                                        60 + (30 + n * 40) * w + 40 * x,
                                        65 + (30 + n * 40) * z + 40 * y,
                                    ),
                                ),
                                "blue",
                                2,
                                "curve",
                            )

                            draw.line(
                                (
                                    (
                                        40 + (30 + n * 40) * (w + 1) + 40 * x,
                                        35 + (30 + n * 40) * z + 40 * y,
                                    ),
                                    (
                                        35 + (30 + n * 40) * (w + 1) + 40 * x,
                                        40 + (30 + n * 40) * z + 40 * y,
                                    ),
                                    (
                                        40 + (30 + n * 40) * (w + 1) + 40 * x,
                                        45 + (30 + n * 40) * z + 40 * y,
                                    ),
                                ),
                                "orange",
                                2,
                                "curve",
                            )

        if save:
            nl, sep, nr = util.reverse_partition(save, '.')
            img.save(f'{nl}-{pi}{sep}{nr}')

    return imgs


def draw_base_5d(
    n, l, c, p, wallLR, wallUD, ladder, tunnel, transport, step, show=True, save="output.png"
):
    return draw_base_5d_with_magic_port(
        n, l, c, p, wallLR, wallUD, ladder, tunnel, transport, {}, step, show=show, save=save
    )


def example_draw_5d_with_magic_port(n, l, c, p):
    all_node = [
        (x, y, z, w, pi)
        for x in range(n)
        for y in range(n)
        for z in range(l)
        for w in range(c)
        for pi in range(p)
    ]
    random.shuffle(all_node)
    all_port_type = [
        (t + 1, c)
        for t in range(12)
        for c in ["pink", "skyblue", "yellowgreen", "orange", "mediumpurple"]
    ]
    random.shuffle(all_port_type)
    all_port_type = all_port_type[: len(all_node)]
    nodes_per_port = len(all_node) / len(all_port_type)
    magic = {}
    for i, pt in enumerate(all_port_type):
        magic[pt] = all_node[int(i * nodes_per_port) : int((i + 1) * nodes_per_port)]
    draw_base_5d_with_magic_port(
        n,
        l,
        c,
        p,
        [[
            [
                [
                    [
                        random.choice(
                            [
                                0b0000,
                                0b0000,
                                0b0011,
                                0b0011,
                                0b1000,
                                0b0100,
                                0b0010,
                                0b0001,
                            ]
                        )
                        for _ in range(n + 1)
                    ]
                    for _ in range(n)
                ]
                for _ in range(l)
            ]
            for _ in range(c)
        ]for _ in range(p)],
        [[
            [
                [
                    [
                        random.choice(
                            [
                                0b0000,
                                0b0000,
                                0b0011,
                                0b0011,
                                0b1000,
                                0b0100,
                                0b0010,
                                0b0001,
                            ]
                        )
                        for _ in range(n)
                    ]
                    for _ in range(n + 1)
                ]
                for _ in range(l)
            ]
            for _ in range(c)
        ]for _ in range(p)],
        [[
            [
                [[random.choice([True, False]) for _ in range(n)] for _ in range(n)]
                for _ in range(l - 1)
            ]
            for _ in range(c)
        ]for _ in range(p)],
        [[
            [
                [[random.choice([True, False]) for _ in range(n)] for _ in range(n)]
                for _ in range(l)
            ]
            for _ in range(c - 1)
        ]for _ in range(p)],
        [[
            [
                [[random.choice([True, False]) for _ in range(n)] for _ in range(n)]
                for _ in range(l)
            ]
            for _ in range(c)
        ]for _ in range(p-1)],
        magic,
        [[
            [
                [[random.randint(0, 9) for _ in range(n)] for _ in range(n)]
                for _ in range(l)
            ]
            for _ in range(c)
        ]for _ in range(p)],
        save='example_5d.png',
    )

def draw_tree_5d(n, base, tree, color):
    draw = [ImageDraw.Draw(b) for b in base]

    def yield_line(tree):
        for sub in tree[1]:
            yield (tree[0], sub[0])
            yield from yield_line(sub)

    for line in yield_line(tree):
        if line[0][2:] != line[1][2:]:
            continue
        draw[line[0][4]].line(
            (
                (
                    50 + line[0][0] * 40 + (30 + 40 * n) * line[0][3],
                    50 + line[0][1] * 40 + (30 + 40 * n) * line[0][2],
                ),
                (
                    50 + line[1][0] * 40 + (30 + 40 * n) * line[1][3],
                    50 + line[1][1] * 40 + (30 + 40 * n) * line[1][2],
                ),
            ),
            color,
            width=1,
        )


def draw_answer_5d(n, base, answer, color):
    draw = [ImageDraw.Draw(b) for b in base]

    def yield_line(answer):
        yield (answer[0], answer[1])
        if len(answer) > 2:
            yield from yield_line(answer[1:])

    for line in yield_line(answer):
        if line[0][2:] != line[1][2:]:
            continue
        draw[line[0][4]].line(
            (
                (
                    50 + line[0][0] * 40 + (30 + 40 * n) * line[0][3],
                    50 + line[0][1] * 40 + (30 + 40 * n) * line[0][2],
                ),
                (
                    50 + line[1][0] * 40 + (30 + 40 * n) * line[1][3],
                    50 + line[1][1] * 40 + (30 + 40 * n) * line[1][2],
                ),
            ),
            color,
            width=2,
        )


def dye_area_5d(n, base, area, color, d):
    draw = [ImageDraw.Draw(b) for b in base]

    def yield_area(area):
        for sub in area:
            if (
                len(sub) == 5
                and all(map(lambda x: isinstance(x, int), sub))
            ):
                yield sub
            else:
                yield from yield_area(sub)

    for area in yield_area(area):
        draw[area[4]].rectangle(
            (
                (
                    40 + area[0] * 40 + d + (30 + 40 * n) * area[3],
                    40 + area[1] * 40 + d + (30 + 40 * n) * area[2],
                ),
                (
                    60 + area[0] * 40 + d + (30 + 40 * n) * area[3],
                    60 + area[1] * 40 + d + (30 + 40 * n) * area[2],
                ),
            ),
            fill=None,
            outline=color,
        )

if __name__ == "__main__":
    example_draw_5d_with_magic_port(10, 3, 2, 4)
