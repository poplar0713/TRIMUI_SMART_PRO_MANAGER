"""Offline illustrations of keys, menus and file layouts for the TG5040.

Keep physical legends, firmware menu names and file paths as printed on the
device. The reader supplies the translated caption above each diagram.
"""
from PySide6.QtCore import QRect, Qt
from PySide6.QtGui import QColor, QFont, QFontMetrics, QPainter, QPen, QPixmap

from . import TOPICS
from ..design import INK, LILAC, MINT, icon


# One-based, matching the numbers displayed by Guide.
_STEPS = {
    "start": 1, "keys": 3, "language": 2, "favorites": 2, "saves": 2, "power": 3,
    "usb": 1, "library": 2, "card": 3, "retroarch": 2, "psp": 2, "ds": 1,
    "discs": 2, "wireless": 1, "multiplayer": 1, "streaming": 2,
    "crossmix": 2, "update": 1, "trouble": 1,
}


def diagrams(topic):
    return {_STEPS[topic]: topic} if topic in _STEPS else {}


_PANEL = "#262c44"
_BG = "#121625"
_TEXT = "#f1f2ff"
_TEAL = "#183c40"
_LAVENDER = "#d0bfff"


class _Canvas:
    def __init__(self, painter):
        self.p = painter
        painter.setRenderHint(QPainter.Antialiasing)
        # Menu paths read in the order of the arrows even with an Arabic UI.
        painter.setLayoutDirection(Qt.LeftToRight)

    def box(self, x, y, width, height, fill=_PANEL, radius=18):
        self.p.setPen(Qt.NoPen)
        self.p.setBrush(QColor(fill))
        self.p.drawRoundedRect(QRect(x, y, width, height), radius, radius)

    def line(self, x, y, x2, y2, color=LILAC):
        self.p.setPen(QPen(QColor(color), 7, Qt.SolidLine, Qt.RoundCap))
        self.p.drawLine(x, y, x2, y2)

    def text(self, x, y, width, value, size=39, ink=_TEXT):
        font = QFont()
        font.setBold(True)
        font.setPixelSize(size)
        while QFontMetrics(font).horizontalAdvance(value) > width and size > 16:
            size -= 1
            font.setPixelSize(size)
        self.p.setFont(font)
        self.p.setPen(QColor(ink))
        self.p.drawText(QRect(x, y - 42, width, 84), Qt.AlignCenter, value)

    def symbol(self, x, y, name, color=LILAC):
        icon(name, color).paint(self.p, QRect(x - 30, y - 30, 60, 60))

    def key(self, x, y, width, label, accent=False):
        self.box(x, y - 34, width, 81, "#296a66" if accent else "#655690")
        self.box(x, y - 39, width, 77, MINT if accent else _LAVENDER)
        self.text(x + 10, y - 1, width - 20, label, 38, INK)

    def route(self, *items):
        """Three landmarks with readable menu labels and a distinct destination."""
        for n, (symbol, label) in enumerate(items):
            x = 24 + n * 344
            if n:
                self.symbol(x - 30, 150, "forward")
            self.box(x, 40, 284, 220, _TEAL if n == 2 else _PANEL)
            self.symbol(x + 142, 104, symbol, MINT if n == 2 else _LAVENDER)
            self.text(x + 11, 190, 262, label, 41, MINT if n == 2 else _TEXT)

    def handheld(self, x, y, title=""):
        """Schematic front view, width 310, height 140."""
        self.box(x, y + 8, 310, 135, "#69578f", 30)
        self.box(x, y, 310, 135, _LAVENDER, 30)
        self.box(x + 61, y + 13, 188, 108, _BG, 10)
        self.line(x + 15, y + 48, x + 47, y + 48, INK)
        self.line(x + 31, y + 32, x + 31, y + 64, INK)
        for dx, dy in ((0, -16), (0, 16), (16, 0), (-16, 0)):
            self.box(x + 273 + dx, y + 42 + dy, 12, 12, INK, 6)
        for dx in (17, 265):
            self.box(x + dx, y + 82, 28, 28, "#655690", 14)
        if title:
            self.text(x + 68, y + 65, 174, title, 39, MINT)

    def port(self, x, y):
        self.box(x - 34, y - 12, 68, 24, MINT, 12)
        self.box(x - 28, y - 7, 56, 14, INK, 7)

    def buttons(self, lang, topic):
        if topic == "start":
            self.route(("card", "microSD"), ("console", "TF"), ("clock", "POWER   3 s"))
        elif topic == "keys":
            self.handheld(49, 78)
            for y, port, target, symbol in ((78, "HOST", "USB", "console"), (217, "DC", "PC", "app")):
                self.port(204, y)
                self.line(245, y, 439, y, MINT)
                self.box(448, y - 47, 523, 94)
                self.text(461, y, 168, port, 41, MINT)
                self.symbol(681, y, "forward")
                self.symbol(778, y, symbol)
                self.text(825, y, 137, target)
        elif topic == "power":
            for y, key, sign in ((81, "L1", "−"), (216, "R1", "+")):
                self.key(66, y, 219, "START")
                self.symbol(345, y, "plus")
                self.key(406, y, 145, key, True)
                self.symbol(632, y, "forward")
                self.text(712, y, 194, "☀  " + sign, 60, MINT)
        elif topic == "favorites":
            for side in (0, 1):
                x = 30 + 650 * side
                self.handheld(x, 80)
                for i in range(6 if side else 3):
                    row, col = divmod(i, 3)
                    self.box(x + 79 + 54 * col, 128 - side * 24 + row * 48,
                             44, 39, MINT if i == 0 else "#786da2", 6)
            self.key(392, 118, 236, "START", True)
            self.symbol(510, 209, "sync")
        elif topic == "crossmix":
            steps = TOPICS[topic][lang][2]
            for i, key in enumerate(("R2", "L2")):
                y = 80 + 137 * i
                self.key(41, y, 167, "MENU")
                self.symbol(263, y, "plus")
                self.key(320, y, 121, key, True)
                self.symbol(501, y, "forward")
                self.text(552, y, 435, steps[i + 1][0], 38)
        elif topic == "saves":
            for i, action in enumerate(("Save State", "Load State")):
                y = 81 + i * 135
                self.key(43, y, 183, "MENU")
                self.symbol(290, y, "forward")
                self.text(350, y, 292, action, 42)
                self.symbol(696, y, "forward")
                self.box(760, y - 44, 215, 88, _TEAL)
                self.text(770, y, 195, "Slot  1", 42, MINT)

    def files(self, topic):
        if topic == "library":
            for i, (symbol, folder, suffix) in enumerate((("play", "Roms", ".gba"), ("artwork", "Imgs", ".png"))):
                y = 82 + 136 * i
                self.box(36, y - 53, 948, 106)
                self.symbol(112, y, symbol)
                self.text(177, y, 339, folder + " / GBA /", 46)
                self.box(557, y - 38, 152, 76, MINT)
                self.text(557, y, 152, "Sky", 46, INK)
                self.text(725, y, 152, suffix, 46)
        elif topic == "card":
            self.symbol(170, 109, "card", MINT)
            self.text(36, 193, 268, "FAT32", 46)
            self.line(306, 148, 375, 148)
            self.line(375, 59, 375, 237)
            for i, folder in enumerate(("Roms", "Emus", "RetroArch")):
                y = 59 + i * 89
                self.line(375, y, 450, y)
                self.box(460, y - 38, 481, 76)
                self.symbol(520, y, "folder", MINT)
                self.text(600, y, 300, folder, 41)
        elif topic == "discs":
            self.symbol(209, 105, "notebook")
            self.text(31, 186, 356, "Sky.m3u", 46)
            self.symbol(429, 150, "forward")
            self.box(505, 33, 480, 234, _TEAL)
            for i in range(2):
                self.text(530, 101 + 96 * i, 430, f"Sky (Disc {i + 1}).cue", 41, MINT)

    def network(self, topic):
        if topic == "usb":
            self.handheld(48, 52, "USB Storage")
            self.line(203, 198, 203, 244, MINT)
            self.line(203, 244, 848, 244, MINT)
            self.line(848, 244, 848, 195, MINT)
            self.port(203, 193)
            self.text(373, 158, 297, "DC  ·  USB-C", 40, MINT)
            self.symbol(848, 88, "app")
            self.text(740, 156, 216, "PC")
        elif topic == "multiplayer":
            self.handheld(30, 76, "1P")
            self.handheld(680, 76, "2P")
            self.symbol(510, 86, "wifi", MINT)
            self.text(356, 155, 308, "Wi-Fi")
            self.text(356, 215, 308, "Netplay", 41, MINT)
        elif topic == "streaming":
            self.handheld(51, 76, "Moonlight")
            self.text(403, 104, 183, "PIN", 46, MINT)
            self.symbol(493, 188, "forward", MINT)
            self.box(640, 47, 333, 205)
            self.symbol(806, 110, "app")
            self.text(658, 190, 297, "Sunshine")

    def draw(self, lang, topic):
        routes = {
            "language": (("toolbox", "Settings"), ("emulators", "System"), ("lang", "Language")),
            "wireless": (("toolbox", "Settings"), ("wifi", "Wi-Fi"), ("check", "ON")),
            "update": (("toolbox", "Settings"), ("info", "Device Information"), ("console", "TG5040")),
            "trouble": (("games", "Game"), ("console", "MENU"), ("refresh", "Refresh Roms")),
            "retroarch": (("toolbox", "Video"), ("app", "Scaling"), ("artwork", "Aspect Ratio")),
            "psp": (("artwork", "Graphics"), ("app", "Rendering resolution"), ("check", "1× PSP")),
            "ds": (("console", "MENU"), ("toolbox", "Change Options"), ("app", "Video options")),
        }
        if topic in routes:
            self.route(*routes[topic])
        elif topic in ("library", "card", "discs"):
            self.files(topic)
        elif topic in ("usb", "multiplayer", "streaming"):
            self.network(topic)
        else:
            self.buttons(lang, topic)


def render_diagram(lang, diagram_id):
    image = QPixmap(1020, 300)
    image.fill(QColor(_BG))
    with QPainter(image) as painter:
        _Canvas(painter).draw(lang, diagram_id)
    return image
