"""Pixel illustrations for management tools on a 28 × 24 grid."""
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPainter, QPixmap


def tool_art(key: str, scale: int = 2) -> QPixmap:
    pix = QPixmap(28 * scale, 24 * scale)
    pix.fill(Qt.transparent)
    p = QPainter(pix)
    p.scale(scale, scale)
    ink, navy, purple = "#11152e", "#343366", "#6455af"
    cream, gold, peach = "#fff2ba", "#ffce59", "#ff8e56"
    ice, mint, lilac = "#e4fcff", "#52efce", "#b49aff"

    def box(x, y, w, h, color):
        p.fillRect(x, y, w, h, QColor(color))

    def bevel(x, y, w, h, color):
        box(x + 1, y, w - 2, h, color)
        box(x, y + 1, w, h - 2, color)

    def glint(x, y, color):
        box(x - 1, y, 3, 1, color)
        box(x, y - 1, 1, 3, color)

    if key == "organize":
        # Stacked cartridges, each with a recessed label and gold contacts.
        for x, y, body, light, shadow in (
            (9, 1, mint, ice, "#258898"), (3, 5, gold, cream, "#cb5742")
        ):
            bevel(x - 1, y - 1, 19, 19, ink)
            bevel(x, y + 1, 17, 16, shadow)
            bevel(x, y, 16, 16, body)
            box(x + 1, y, 14, 1, light)
            box(x, y + 1, 1, 13, light)
            box(x + 2, y + 2, 12, 10, navy)
            box(x + 3, y + 2, 10, 1, ink)
            box(x + 3, y + 14, 10, 3, ink)
            for i in range(5):
                box(x + 3 + i * 2, y + 15, 1, 2, gold)
        for j, row in enumerate(("...#...", "..###..", "#######", ".#####.",
                                 "..###..", ".#####.", ".#...#.")):
            for i, cell in enumerate(row):
                if cell == "#":
                    box(8 + i, 9 + j, 1, 1, cream if j < 3 else gold)
        glint(23, 20, gold)
        glint(4, 2, mint)

    elif key == "artwork":
        # Sunset print in an enamel frame.
        bevel(1, 2, 26, 21, ink)
        bevel(2, 3, 24, 19, "#429da7")
        bevel(2, 3, 24, 17, "#a1f7ed")
        box(3, 3, 22, 1, ice)
        box(4, 5, 20, 13, navy)
        for y, color in enumerate(("#6857bc", "#975fca", "#d473ba", "#ff9485", gold)):
            box(5, 6 + y * 2, 18, 2, color)
        bevel(15, 8, 5, 5, cream)
        box(6, 8, 3, 1, "#ffcab3")
        box(19, 11, 4, 1, "#ffcab3")
        for x in range(5, 23):
            y = min(15, 9 + abs(x - 10), 11 + abs(x - 21))
            box(x, y, 1, 17 - y, purple)
            y = min(16, 12 + abs(x - 7), 13 + abs(x - 18))
            box(x, y, 1, 17 - y, navy)
        box(10, 9, 1, 1, ice)
        box(9, 10, 3, 1, ice)
        glint(24, 4, cream)

    elif key == "storage":
        # The notch and sloping shoulder are the microSD card's silhouette.
        for i, left in enumerate((5, 5, 5, 5, 5, 6, 6, 6, 5, 4, 3, 2, 1, 0)):
            box(5 + left, 1 + i, 18 - left, 1, "#8cdeff")
        bevel(5, 14, 18, 8, "#4478c8")
        box(5, 14, 17, 6, "#8cdeff")
        box(10, 1, 12, 1, ice)
        box(22, 2, 1, 18, "#4478c8")
        box(12, 2, 9, 6, navy)
        for i in range(4):
            box(13 + i * 2, 2, 1, 5, gold)
            box(13 + i * 2, 6, 1, 1, peach)
        box(11, 10, 9, 1, "#4478c8")
        bevel(7, 13, 13, 5, navy)
        for i in range(5):
            box(9 + i * 2, 14, 1, 3, mint if i < 3 else "#6170a3")
        glint(5, 6, ice)
        glint(25, 16, mint)

    elif key == "snapshots":
        bevel(2, 1, 22, 22, ink)
        bevel(3, 2, 20, 20, "#a54587")
        bevel(3, 2, 19, 18, "#ff87b1")
        box(4, 2, 17, 1, "#ffcfde")
        box(3, 3, 1, 16, "#ffcfde")
        box(7, 2, 12, 8, navy)
        box(8, 2, 9, 7, "#cfcaff")
        box(8, 2, 8, 1, ice)
        box(13, 3, 2, 5, navy)
        box(6, 12, 13, 8, "#fff0d9")
        box(8, 14, 7, 1, "#d47699")
        box(8, 16, 5, 1, "#d47699")
        # Clock face, rim and hands.
        for j, width in enumerate((5, 9, 11, 11, 13, 13, 13, 13, 13, 11, 11, 9, 5)):
            box(20 - width // 2, 11 + j, width, 1, ink)
        for j, width in enumerate((5, 7, 9, 11, 11, 11, 11, 11, 9, 7, 5)):
            box(20 - width // 2, 12 + j, width, 1, gold)
        bevel(17, 14, 7, 7, navy)
        box(20, 15, 1, 3, ice)
        box(20, 17, 3, 1, ice)

    elif key == "device_info":
        glint(6, 3, gold)
        glint(22, 21, mint)
        bevel(0, 6, 28, 14, ink)
        bevel(0, 6, 28, 13, purple)
        bevel(0, 6, 28, 11, lilac)
        box(1, 6, 26, 1, "#e0d7ff")
        box(7, 7, 13, 9, ink)
        for y, color in enumerate((purple, "#b566bb", "#ff9e84")):
            box(8, 8 + y * 2, 11, 2, color)
        bevel(13, 10, 4, 4, cream)
        for x in range(8, 19):
            y = min(14, 11 + abs(x - 10), 12 + abs(x - 18))
            box(x, y, 1, 15 - y, navy)
        box(2, 10, 4, 2, ink)
        box(3, 9, 2, 4, ink)
        box(3, 14, 3, 1, purple)
        box(22, 15, 3, 1, purple)
        for x, y, color in ((23, 8, ink), (21, 10, ink), (25, 10, "#bc3670"), (23, 12, ink)):
            box(x, y, 2, 2, color)

    elif key == "inspect":
        for x in range(5, 24, 4):
            box(x, 1, 2, 21, gold)
            box(3, x - 2, 22, 2, gold)
        bevel(4, 3, 20, 18, ink)
        bevel(5, 4, 18, 16, purple)
        bevel(7, 6, 14, 12, navy)
        for x, y in ((9, 11), (11, 13), (13, 11), (15, 9), (17, 7)):
            box(x, y, 3, 3, mint)
        glint(24, 3, ice)
    elif key == "lists":
        bevel(4, 3, 19, 21, ink)
        bevel(5, 1, 18, 21, purple)
        bevel(6, 1, 16, 20, lilac)
        box(8, 4, 12, 15, cream)
        for y in (6, 10, 14):
            box(9, y, 2, 2, peach)
            box(13, y, 6, 2, navy)
        for n in range(8):
            box(16 + n, 18 - n, 3, 3, gold)
        glint(24, 5, mint)
    elif key == "wireless":
        # Concentric signal bands with stepped outer highlights.
        for top, widths, color, shade in (
            (1, (10, 16, 20, 22, 24, 26), mint, "#28949b"),
            (7, (8, 12, 16, 18), "#7edbff", "#4587ce"),
            (13, (4, 8, 10), lilac, purple),
        ):
            for j, width in enumerate(widths):
                for x in (14 - width // 2, 14 + width // 2 - 3):
                    box(x, top + j, 3, 4, shade)
                    box(x, top + j, 3, 3, color)
            box(14 - widths[0] // 2, top, widths[0], 3, color)
            box(14 - widths[0] // 2, top, widths[0], 1, ice)
        bevel(12, 20, 4, 4, purple)
        bevel(12, 19, 4, 4, "#e1caff")
        for i in range(3):
            box(4 - i, 14 + i, 2 + 2 * i, 1, gold)
            box(22 - i, 21 - i, 2 + 2 * i, 1, peach)
        box(4, 17, 2, 5, gold)
        box(22, 14, 2, 5, peach)
    p.end()
    return pix
