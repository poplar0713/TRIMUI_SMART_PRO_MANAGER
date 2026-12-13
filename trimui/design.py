"""Small, locally drawn icons and pixel art for the desktop interface."""
from PySide6.QtCore import QByteArray, QPoint, QRect, QSize, Qt
from PySide6.QtGui import QColor, QGuiApplication, QIcon, QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import QComboBox, QLabel, QPushButton, QWidget

MINT = "#61e6be"
LILAC = "#b59aff"
MUTED = "#a1aac1"
INK = "#171426"

STYLES = """
QWidget {color:#eff2fa; font-size:14px; background:#11131c; selection-background-color:#675595;}
QWidget#side {background:#191c29; border-right:1px solid #2a2e40;}
QLabel {background:transparent;}
QLabel#heading {font-size:26px; font-weight:700;}
QLabel#section {font-size:18px; font-weight:700;}
QLabel#muted {color:#a1aac1;}
QLabel#note {color:#a1aac1;font-size:13px;}
QLabel#number {background:#312946;color:#c7afff;padding:4px 9px;border-radius:6px;font-weight:650;}
QLabel#badge {color:#61e6be;font-weight:600;}
QCheckBox::indicator:unchecked,QListWidget::indicator:unchecked,QTreeWidget::indicator:unchecked {
background:#242a40; border:1px solid #8994b2; border-radius:3px; width:13px; height:13px;}
QPushButton,QComboBox,QLineEdit,QSpinBox {min-height:38px; background:#222637;
border:1px solid #353b51; border-radius:8px; padding:0px 13px;}
QPushButton {font-weight:600;}
QPushButton:hover,QComboBox:hover {background:#2c3147; border-color:#535b7a;}
QPushButton:pressed {background:#343853;}
QPushButton#primary {background:#b59aff;color:#161324;border-color:#b59aff;font-weight:700;}
QPushButton#primary:hover {background:#c6b0ff;border-color:#c6b0ff;}
QPushButton#danger {background:#4d293b;color:#ffb5c7;border-color:#804357;}
QPushButton#danger:hover {background:#65364d;}
QPushButton#link {background:transparent; color:#c3aeff; border:none;padding:0px 4px;}
QPushButton#link:hover {color:white;}
QPushButton#nav {text-align:left; border:none; background:transparent; color:#adb4cb;
font-size:15px; padding-left:14px; min-height:46px; border-radius:8px;}
QPushButton#nav:hover {background:#23283b;}
QPushButton#nav:checked {background:#352e50;color:#d3c2ff;}
QPushButton:disabled,QPushButton#primary:disabled,QPushButton#danger:disabled {background:#222533; color:#788098; border-color:#30364a;}
QLineEdit,QComboBox,QSpinBox {background:#1c2030; min-height:40px;}
QLineEdit:focus,QComboBox:focus,QPushButton:focus,QSpinBox:focus {border-color:#ae94ff;}
QComboBox {padding-right:11px;}
QComboBox::drop-down {border:0px; width:24px;}
QComboBox::down-arrow {image:none;}
QComboBox QAbstractItemView,QMenu {background:#212536;border:1px solid #3e445a;outline:0; selection-background-color:#423960;}
QMenu::item {padding:8px 14px;}
QMenu::item:selected {background:#423960;}
QListView#grid {background:transparent; border:0; outline:none;}
QListWidget {border:1px solid #30354b; background:#191d2a; padding:6px; border-radius:7px; outline:0;}
QListWidget::item {padding:4px 2px;}
QScrollBar:vertical, QScrollBar:horizontal {background:transparent; border:none; margin:0;}
QScrollBar:vertical {width:10px;}
QScrollBar:horizontal {height:10px;}
QScrollBar::handle {background:#42495f; border-radius:4px; min-height:25px; min-width:25px;}
QScrollBar::handle:hover {background:#70668d;}
QScrollBar::add-line,QScrollBar::sub-line {width:0; height:0;}
QScrollBar::add-page,QScrollBar::sub-page {background:none;}
QProgressBar {border:none; background:#2b3144; min-height:10px; border-radius:5px;}
QProgressBar::chunk {background:#61e6be; border-radius:5px;}
QToolTip {padding:5px; background:#2e3348;color:#f1f3fc;border:1px solid #4d5370;}
"""

_PATHS = {
    "lock": "M5 10H19V21H5Z M8 10V7A4 4 0 0 1 16 7V10 M12 14V17",
    "toolbox": "M3 7H21V21H3Z M8 7V3H16V7 M3 12H21 M10 12V15H14V12",
    "wifi": "M2 8Q12 0 22 8 M5 12Q12 6 19 12 M8 16Q12 12 16 16 M12 20V19",
    "artwork": "M3 3H21V21H3Z M4 18L10 11L15 16L18 13L21 16 M15 7H17V9H15Z",
    "star": "M12 2L15 9L22 10L17 15L18 22L12 18L6 22L7 15L2 10L9 9Z",
    "notebook": "M6 3H20V21H6Z M3 7H8 M3 12H8 M3 17H8 M12 8H16 M12 12H16",
    "console": "M3 5H21Q23 5 23 7V17Q23 19 21 19H3Q1 19 1 17V7Q1 5 3 5Z M8 8H16V16H8Z M3 12H6 M4.5 10.5V13.5 M18.5 13V13.1 M20.5 11V11.1",
    "app": "M2 4H22V17H2Z M8 21H16 M12 17V21 M2 8H22 M5 6H6",
    "update": "M12 3V15 M6 9L12 15L18 9 M4 15V20H20V15",
    "emulators": "M5 5H19V19H5Z M9 9H15V15H9Z M9 2V5 M15 2V5 M9 19V22 M15 19V22 M2 9H5 M2 15H5 M19 9H22 M19 15H22",
    "info": "M21 12A9 9 0 1 1 3 12A9 9 0 1 1 21 12 M11 11H12V16 M10.5 16H13.5 M12 7.5V7.7",
    "back": "M20 12H4 M11 5L4 12L11 19",
    "forward": "M4 12H20 M13 5L20 12L13 19",
    "dashboard": "M3 20H21 M5 16V10H8V16Z M11 16V4H14V16Z M17 16V7H20V16Z",
    "clock": "M21 12A9 9 0 1 1 3 12A9 9 0 1 1 21 12 M12 6V12L16 14",
    "play": "M7 4L20 12L7 20Z",
    "trophy": "M6 3H18V8Q18 14 12 15Q6 14 6 8Z M6 5H2Q2 12 8 12 M18 5H22Q22 12 16 12 M12 15V20 M8 21H16",
    "games": "M3 4H10V11H3Z M14 4H21V11H14Z M3 15H10V21H3Z M14 15H21V21H14Z",
    "backups": "M3 4H21V16H3Z M8 21H16 M12 16V21 M8 10H16 M13 7L16 10L13 13",
    "guide": "M3 4H9L12 6L15 4H21V19H15L12 21L9 19H3Z M12 6V21",
    "drive": "M2 14L6 4H18L22 14V20H2Z M2 14H22 M6 17H7 M11 17H12",
    "refresh": "M20 5V11H14 M20 11A8.3 8.3 0 1 0 19 16",
    "sync": "M3 8H21L16 3 M21 16H3L8 21",
    "plus": "M12 5V19 M5 12H19",
    "search": "M17 10A7 7 0 1 1 3 10A7 7 0 1 1 17 10 M15 15L21 21",
    "save": "M4 3H16L21 8V21H4Z M8 3V10H16V3 M9 21V15H16V21",
    "folder": "M3 5H10L12 8H21V20H3Z",
    "lang": "M21 12A9 9 0 1 1 3 12A9 9 0 1 1 21 12 M3 12H21 M12 3Q4 12 12 21Q20 12 12 3",
    "sort": "M4 5H20 M4 12H15 M4 19H10",
    "card": "M5 7L10 2H19V22H5Z M10 8V6 M13 8V6 M16 8V6",
    "check": "M4 12L10 18L21 6",
    "alert": "M12 3L22 21H2Z M12 9V14 M12 17V17.2",
}


def icon(name, color=MUTED):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" '
           f'fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round" '
           f'stroke-linecap="round"><path d="{_PATHS[name]}"/></svg>')
    pix = QPixmap(60, 60)
    pix.fill(Qt.transparent)
    painter = QPainter(pix)
    QSvgRenderer(QByteArray(svg.encode())).render(painter)
    painter.end()
    return QIcon(pix)


def label(text="", style="", wrap=False):
    widget = QLabel(text, objectName=style)
    widget.setTextFormat(Qt.PlainText)
    widget.setWordWrap(wrap)
    return widget


def button(text, callback=None, style="", symbol=None):
    btn = QPushButton(text, objectName=style)
    btn.setCursor(Qt.PointingHandCursor)
    if symbol:
        btn.setIcon(icon(symbol, INK if style == "primary" else MUTED))
        btn.setIconSize(QSize(19, 19))
    if callback:
        btn.clicked.connect(callback)
    return btn


def info_button(callback, title=""):
    btn = button("", callback)
    btn.setIcon(icon("info", LILAC))
    btn.setIconSize(QSize(21, 21))
    btn.setAccessibleName(title)
    btn.setToolTip(title)
    btn.setAutoDefault(False)
    btn.setStyleSheet("""
        QPushButton {background:transparent; min-height:30px; padding:0; border:1px solid transparent;}
        QPushButton:hover, QPushButton:focus {background:#403657; border-color:#9682d7;}""")
    btn.setFixedSize(32, 32)
    return btn


class Combo(QComboBox):
    def paintEvent(self, event):
        super().paintEvent(event)
        p = QPainter(self)
        x, y = (19 if self.isRightToLeft() else self.width() - 19), self.height() // 2
        p.setPen(Qt.NoPen)
        p.setBrush(QColor(MUTED))
        p.drawPolygon([QPoint(x-5, y-2), QPoint(x+5, y-2), QPoint(x, y+3)])
        p.end()


def pretty_size(n):
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1000 or unit == "TB":
            size = f"{n:,.0f} B" if unit == "B" else f"{n:,.1f} {unit}"
            return f"\u2066{size}\u2069" if QGuiApplication.isRightToLeft() else size
        n /= 1000


def wordmark():
    # Original 5x7 block lettering, three physical pixels per cell.
    glyphs = [
        (31, 4, 4, 4, 4, 4, 4), (30, 17, 17, 30, 20, 18, 17),
        (31, 4, 4, 4, 4, 4, 31), (17, 27, 21, 21, 17, 17, 17),
        (17, 17, 17, 17, 17, 17, 14), (31, 4, 4, 4, 4, 4, 31)
    ]
    pix = QPixmap(105, 21)
    pix.fill(Qt.transparent)
    painter = QPainter(pix)
    for i, rows in enumerate(glyphs):
        for y, row in enumerate(rows):
            for x in range(5):
                if row & (16 >> x):
                    painter.fillRect(i * 18 + x * 3, y * 3, 3, 3, QColor("#f4f2ff"))
    painter.end()
    return pix


def console(scale=4, stars=True, tint=LILAC):
    """Handheld with a miniature sunrise on its screen."""
    pix = QPixmap(76 * scale, 36 * scale)
    pix.fill(Qt.transparent)
    p = QPainter(pix)
    p.scale(scale, scale)

    def box(x, y, w, h, c):
        p.fillRect(QRect(x, y, w, h), QColor(c))

    def cross(x, y, c):
        box(x - 1, y, 3, 1, c)
        box(x, y - 1, 1, 3, c)

    if stars:
        for x, y, c in [(4, 21, tint), (10, 5, MINT), (65, 7, tint),
                        (71, 19, MINT), (54, 2, "#ffcc86"), (23, 3, "#edeaff")]:
            cross(x, y, c)
        for x, y in [(5, 10), (15, 27), (57, 31), (67, 25), (37, 1), (20, 8), (60, 4)]:
            box(x, y, 1, 1, "#7f83b9")
        box(19, 32, 38, 1, "#26273e")
        box(24, 33, 28, 1, "#212339")
    for offset, c in [(2, "#554485"), (0, tint)]:
        box(18, 8 + offset, 40, 19, c)
        box(16, 9 + offset, 44, 17, c)
        box(15, 11 + offset, 46, 13, c)
    box(18, 8, 39, 1, "#e7deff")
    box(16, 10, 1, 12, "#e7deff")
    box(25, 10, 26, 15, INK)
    for i, c in enumerate(["#483d94", "#6e57b2", "#9d6cbc", "#db819e", "#ffae88", "#ffcf8e"]):
        box(26, 11 + 2 * i, 24, 2, c)
    box(39, 14, 4, 6, "#ffeab6")
    box(38, 15, 6, 4, "#ffeab6")
    for x, y in [(28, 13), (33, 12), (35, 15), (47, 13)]:
        box(x, y, 1, 1, "white")
    for x in range(24):
        y = min(20, 16 + abs(5 - x), 17 + abs(21 - x))
        box(26 + x, y, 1, 24 - y, "#554893")
        y = min(22, 19 + abs(10 - x), 19 + abs(23 - x))
        box(26 + x, y, 1, 24 - y, "#24244f")
    box(18, 15, 6, 2, INK)
    box(20, 13, 2, 6, INK)
    for x, y, c in [(54, 13, INK), (56, 15, "#fc899f"), (54, 17, MINT), (52, 15, INK)]:
        box(x, y, 2, 2, c)
    for x in (20, 53):
        box(x, 21, 3, 2, "#4e4477")
    p.end()
    return pix


class Meter(QWidget):
    def __init__(self):
        super().__init__()
        self.fraction = 0
        self.setFixedHeight(10)

    def paintEvent(self, event):
        p = QPainter(self)
        count = 24
        for i in range(count):
            x = round(i * self.width() / count)
            end = round((i + 1) * self.width() / count)
            color = MINT if self.fraction < 0.95 else "#ffb575"
            p.fillRect(x, 0, end - x - 2, 10,
                       QColor(color if i < round(self.fraction * count) else "#383e54"))
        p.end()
