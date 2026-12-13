"""Pixel illustrations for the emulator browser, drawn on a 24 × 24 grid."""
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPainter, QPixmap

from .design import INK, LILAC, MINT


def machine_icon(code: str, scale: int = 2) -> QPixmap:
    code = code.upper()
    pix = QPixmap(24 * scale, 24 * scale)
    pix.fill(Qt.transparent)
    p = QPainter(pix)
    p.scale(scale, scale)
    white, sky, gold, pink = "#f3edff", "#80ceff", "#ffce83", "#ff87ae"
    shade, dark = "#645586", "#383052"

    def block(x, y, w, h, color):
        p.fillRect(x, y, w, h, QColor(color))

    def shell(x, y, w, h, color):
        # Chamfered plastic housing with a shaded lip and a top highlight.
        block(x + 1, y + 1, w - 2, h, shade)
        block(x, y + 1, w, h - 2, color)
        block(x + 1, y, w - 2, h, color)
        block(x + 1, y, w // 2, 1, white)

    def pad(x, y):
        block(x - 2, y, 5, 1, INK)
        block(x, y - 2, 1, 5, INK)

    def screen(x, y):
        block(x - 1, y - 1, 10, 8, INK)
        block(x, y, 8, 6, "#5443a3")
        block(x, y + 3, 8, 2, "#cf7cb1")
        block(x + 5, y + 2, 2, 2, gold)
        block(x + 1, y + 1, 1, 1, white)
        block(x + 1, y + 4, 3, 2, dark)
        block(x + 2, y + 3, 1, 1, dark)
        block(x, y + 5, 8, 1, dark)

    if code in {"ARCADE", "CPS1", "CPS2", "CPS3", "FBNEO", "MAME", "MAME2003PLUS", "NEOGEO", "PGM"}:
        color = {"CPS1": gold, "CPS2": sky, "CPS3": pink, "FBNEO": MINT,
                 "MAME": sky, "MAME2003PLUS": MINT, "NEOGEO": pink, "PGM": gold}.get(code, LILAC)
        shell(5, 1, 14, 20, color)
        block(6, 4, 12, 10, dark)
        block(8, 2, 8, 1, INK)
        screen(8, 6)
        block(4, 14, 16, 2, white)
        block(7, 12, 1, 3, INK)
        block(6, 11, 3, 2, pink)
        for x in (12, 15):
            block(x, 13, 2, 1, gold)
        block(7, 16, 10, 5, dark)
        block(10, 17, 4, 2, shade)
        block(11, 17, 1, 2, gold)
    elif code in {"GBA", "GG", "NGP", "PSP", "PPSSPP", "WS", "WSC"}:
        color = {"GG": sky, "NGP": gold, "PSP": white, "PPSSPP": white,
                 "WS": MINT, "WSC": MINT}.get(code, LILAC)
        shell(1, 6, 22, 11, color)
        screen(8, 9)
        pad(4, 11)
        block(18, 12, 2, 2, dark)
        block(20, 10, 2, 2, "#ba467a")
    elif code in {"GB", "GBC"}:
        shell(5, 2, 14, 19, white if code == "GB" else MINT)
        screen(8, 5)
        pad(9, 15)
        block(13, 15, 2, 2, "#ba467a")
        block(16, 14, 2, 2, "#ba467a")
        block(10, 19, 4, 1, shade)
    elif code == "NDS":
        for y in (1, 12):
            shell(3, y, 18, 10, sky)
            screen(8, y + 2)
        block(4, 16, 2, 1, INK)
        block(18, 16, 2, 1, pink)
    elif code in {"ATARI2600", "ATARI7800"}:
        shell(3, 13, 18, 7, gold if code == "ATARI2600" else sky)
        block(3, 17, 18, 2, dark)
        block(5, 12, 3, 2, pink)
        block(9, 13, 7, 2, INK)
        block(11, 7, 3, 7, dark)
        block(11, 7, 1, 6, white)
        shell(9, 3, 7, 6, pink)
    elif code in {"DC", "PS", "SS"}:
        color = {"DC": gold, "PS": LILAC, "SS": sky}[code]
        shell(3, 4, 18, 16, white)
        block(3, 17, 18, 3, shade)
        for i, width in enumerate((6, 8, 10, 10, 10, 10, 10, 10, 8, 6)):
            block(12 - width // 2, 6 + i, width, 1, color)
        block(10, 9, 4, 4, white)
        block(11, 10, 2, 2, shade)
        block(5, 18, 2, 1, MINT)
        block(9, 18, 9, 1, INK)
    elif code in {"FC", "NES", "SFC", "SNES", "MD", "N64", "MS", "PCE", "BEST"}:
        color = {"FC": pink, "NES": pink, "MD": sky, "N64": MINT,
                 "MS": gold, "PCE": white}.get(code, LILAC)
        x, y = (2, 6) if code == "BEST" else (4, 3)
        if code == "BEST":
            shell(6, 2, 16, 14, MINT)
            shell(4, 4, 16, 14, gold)
        shell(x, y, 16, 16, color)
        block(x + 2, y + 2, 12, 10, dark)
        screen(x + 4, y + 4)
        block(x + 3, y + 13, 10, 3, INK)
        for i in range(4, 13, 2):
            block(x + i, y + 14, 1, 2, gold)
    else:
        shell(1, 6, 22, 11, LILAC)
        for x in (2, 16):
            shell(x, 12, 6, 6, LILAC)
        pad(6, 11)
        block(10, 13, 4, 1, dark)
        block(16, 11, 2, 2, MINT)
        block(19, 9, 2, 2, pink)
    p.end()
    return pix
