"""Step illustrations in the offline guides. Only the current topic holds images."""
from pathlib import Path
from typing import NamedTuple

from PySide6.QtCore import QRectF, Qt, Signal
from PySide6.QtGui import QColor, QPainter, QPainterPath, QPen, QPixmap, QShortcut, QTransform
from PySide6.QtWidgets import (
    QAbstractButton, QDialog, QFrame, QGraphicsScene, QGraphicsView, QHBoxLayout,
    QSizePolicy, QVBoxLayout,
)

from .design import MINT, button, icon
from .i18n import LANGUAGES, translator
from .manual import app_screens, console_diagrams, extra_screens, manager

_ROOT = Path(__file__).resolve().parents[1]


class Example(NamedTuple):
    lang: str
    source: Path | str  # relative file path for a screenshot, diagram ID otherwise
    focus: tuple[float, float, float, float] | None = None

    def load(self):
        if isinstance(self.source, Path):
            return QPixmap(str(_ROOT / self.source))
        return console_diagrams.render_diagram(self.lang, self.source)


def examples(book, lang, topic):
    if book == "console":
        return {number: Example(lang, key) for number, key in console_diagrams.diagrams(topic).items()}
    result = {}
    for folder, module in (("screenshots", app_screens), ("guide-images", extra_screens)):
        for number, (stem, focus) in module.screenshots(lang, topic).items():
            path = Path("docs", folder, f"{lang}-{stem}.png")
            result[number] = Example(lang, path, focus)
    return result


def bundled_paths():
    """Select only the files used in lessons. No personal captures or guide recursion."""
    return sorted({image.source for lang in LANGUAGES for topic in manager.ORDER
                   for image in examples("app", lang, topic).values()})


def _marker(painter, bounds, focus):
    """Paint in viewport coordinates so the border stays thin at any zoom level."""
    x, y, w, h = focus
    rect = QRectF(bounds.x() + x * bounds.width(), bounds.y() + y * bounds.height(),
                  w * bounds.width(), h * bounds.height()).adjusted(-3, -3, 3, 3)
    painter.setRenderHint(QPainter.Antialiasing)
    painter.setBrush(Qt.NoBrush)
    for color, width in (("#0c1321", 5), (MINT, 2.5)):
        painter.setPen(QPen(QColor(color), width))
        painter.drawRoundedRect(rect, 7, 7)


def _fit(box, source, limit=1.0):
    scale = min(limit, box.width() / source.width(), box.height() / source.height())
    target = QRectF(0, 0, source.width() * scale, source.height() * scale)
    target.moveCenter(box.center())
    return target


def _screenshot(p, box, pixmap, focus, rtl):
    """A locator and a close-up of the same control, without cutting through adjacent text."""
    whole = QRectF(pixmap.rect())
    x, y, w, h = focus
    control = QRectF(whole.width() * x, whole.height() * y, whole.width() * w, whole.height() * h)
    side = min(215, round(box.width() * .34))
    if box.width() - side > max(175, control.width() * .68 + 30):
        pane = QRectF(box)
        pane.setWidth(side)
        if rtl:
            pane.moveRight(box.right())
            box = box.adjusted(0, 0, -side, 0)
        else:
            box = box.adjusted(side, 0, 0, 0)
        p.fillRect(pane, QColor("#0c0f19"))
        thumb = _fit(pane.adjusted(9, 9, -9, -9), whole)
        p.drawPixmap(thumb, pixmap, whole)
        p.setPen(QPen(QColor("#505b7c"), 1))
        p.drawRect(thumb)
        area = QRectF(thumb.x() + x * thumb.width(), thumb.y() + y * thumb.height(),
                      w * thumb.width(), h * thumb.height())
        p.setPen(QPen(QColor(MINT), 2))
        p.drawRoundedRect(area.adjusted(-2, -2, 2, 2), 3, 3)
    target = _fit(box.adjusted(14, 12, -14, -12), control, 1.25)
    p.drawPixmap(target, pixmap, control)
    _marker(p, target, (0, 0, 1, 1))


class StepImage(QAbstractButton):
    """A single keyboard-accessible preview. The buttons in it are never live."""

    def __init__(self, text):
        super().__init__()
        self.t = text
        self.example = None
        self.pixmap = QPixmap()
        self.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)
        self.setFixedHeight(168)
        self.setFocusPolicy(Qt.StrongFocus)
        self.setCursor(Qt.PointingHandCursor)
        self.setAttribute(Qt.WA_Hover)
        self.magnifier = icon("search", "#d1bcff")
        self.clicked.connect(self.open_viewer)
        self.hide()

    def set_example(self, example, heading):
        if self.example != example:
            self.example = example
            self.pixmap = example.load() if example else QPixmap()
        self.setVisible(not self.pixmap.isNull())
        if example:
            self.heading = heading
            self.caption = self.t("example_screen" if example.focus else "example_diagram")
            self.setToolTip(self.t("view_image") + " · " + heading)
            self.setAccessibleName(self.caption + " · " + self.toolTip())
            self.update()

    def open_viewer(self):
        if not self.pixmap.isNull():
            viewer = ImageViewer(self)
            viewer.setAttribute(Qt.WA_DeleteOnClose)
            viewer.open()

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key_Return, Qt.Key_Enter):
            self.click()
        else:
            super().keyPressEvent(event)

    def paintEvent(self, event):
        if self.pixmap.isNull():
            return
        p = QPainter(self)
        p.setRenderHints(QPainter.Antialiasing | QPainter.SmoothPixmapTransform)
        outer = QRectF(self.rect()).adjusted(1, 1, -1, -1)
        path = QPainterPath()
        path.addRoundedRect(outer, 9, 9)
        active = self.hasFocus() or self.underMouse()
        p.fillPath(path, QColor("#36314f" if active else "#252b41"))
        p.save()
        p.setClipPath(path)
        box = outer.adjusted(0, 0, 0, -34)
        p.setClipRect(box, Qt.IntersectClip)
        p.fillRect(box, QColor("#121625"))
        if self.example.focus:
            _screenshot(p, box, self.pixmap, self.example.focus, self.isRightToLeft())
        else:
            source = QRectF(self.pixmap.rect())
            p.drawPixmap(_fit(box, source), self.pixmap, source)
        p.restore()
        p.setPen(QPen(QColor("#c7b2ff" if active else "#4a526e"), 2 if active else 1))
        p.drawPath(path)
        footer = outer.adjusted(12, outer.height() - 34, -12, 0).toRect()
        rtl = self.isRightToLeft()
        font = p.font()
        font.setPixelSize(14)
        font.setWeight(font.Weight.DemiBold)
        p.setFont(font)
        link = self.t("view_image")
        span = p.fontMetrics().horizontalAdvance(link)
        p.setPen(QColor("#d1bcff"))
        p.drawText(footer, Qt.AlignVCenter | Qt.AlignAbsolute | (Qt.AlignLeft if rtl else Qt.AlignRight), link)
        x = footer.left() + span + 6 if rtl else footer.right() - span - 22
        self.magnifier.paint(p, x, footer.center().y() - 8, 17, 17)
        if p.fontMetrics().horizontalAdvance(self.caption) + span + 42 <= footer.width():
            p.setPen(QColor("#c1cbe2"))
            p.drawText(footer, Qt.AlignVCenter | Qt.AlignAbsolute | (Qt.AlignRight if rtl else Qt.AlignLeft), self.caption)
        p.end()


class ImageCanvas(QGraphicsView):
    zoomed = Signal(float)

    def __init__(self, pixmap, focus):
        super().__init__()
        self.setLayoutDirection(Qt.LeftToRight)  # already localized inside the screenshot
        self.setFrameShape(QFrame.NoFrame)
        self.setScene(QGraphicsScene(self))
        self.scene().addPixmap(pixmap).setTransformationMode(Qt.SmoothTransformation)
        self.setSceneRect(QRectF(pixmap.rect()))
        self.setBackgroundBrush(QColor("#0b0e16"))
        self.setDragMode(QGraphicsView.ScrollHandDrag)
        self.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.setResizeAnchor(QGraphicsView.AnchorViewCenter)
        self.focus = focus
        self.marked = bool(focus)
        self.fitting = True

    def drawForeground(self, painter, rect):
        if self.marked:
            bounds = self.viewportTransform().mapRect(self.sceneRect())
            painter.save()
            painter.resetTransform()
            _marker(painter, bounds, self.focus)
            painter.restore()

    def fit(self):
        self.fitting = True
        viewport = self.maximumViewportSize()
        bounds = self.sceneRect()
        self._scale(min((viewport.width() - 8) / bounds.width(),
                        (viewport.height() - 8) / bounds.height(), 1.0))
        self.centerOn(bounds.center())

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if self.fitting:
            self.fit()

    def _scale(self, amount):
        amount = min(4, max(.05, amount))
        self.setTransform(QTransform.fromScale(amount, amount))
        self.zoomed.emit(amount)

    def zoom(self, factor):
        self.fitting = False
        self._scale(self.transform().m11() * factor if factor else 1.0)

    def wheelEvent(self, event):
        if event.modifiers() & Qt.ControlModifier and event.angleDelta().y():
            self.zoom(1.25 if event.angleDelta().y() > 0 else .8)
            event.accept()
        else:
            super().wheelEvent(event)

    def set_marked(self, checked):
        self.marked = checked
        self.viewport().update()


class ImageViewer(QDialog):
    """Show a whole sample at first, then allow inspection and panning."""

    def __init__(self, preview):
        super().__init__(preview)
        t = preview.t
        self.setLayoutDirection(preview.layoutDirection())
        self.setWindowTitle(preview.heading + " · " + preview.caption)
        self.setWindowFlag(Qt.WindowContextHelpButtonHint, False)
        self.canvas = ImageCanvas(preview.pixmap, preview.example.focus)
        self.canvas.setAccessibleName(preview.heading)
        column = QVBoxLayout(self)
        column.setContentsMargins(10, 10, 10, 10)
        column.addWidget(self.canvas, 1)
        row = QHBoxLayout()
        row.setSpacing(6)
        column.addLayout(row)
        self.setStyleSheet("""
            QDialog {background:#191d2b;}
            QPushButton {min-height:34px; padding:0 10px; background:#292f47;}
            QPushButton:hover {background:#3b415f;}
            QPushButton:checked {border-color:#61e6be;color:#85f7d6;background:#1d3940;}
        """)

        def control(text, slot, description, *shortcuts):
            btn = button(text, slot)
            btn.setAutoDefault(False)
            btn.setAccessibleName(description)
            btn.setToolTip(description + ("   " + shortcuts[0] if shortcuts else ""))
            row.addWidget(btn)
            for key in shortcuts:
                QShortcut(key, self).activated.connect(btn.click)
            return btn

        self.smaller = control("−", lambda: self.canvas.zoom(.8), t("zoom_out"), "Ctrl+-")
        self.percent = control("100%", lambda: self.canvas.zoom(0), t("actual_size"), "Ctrl+1")
        self.larger = control("+", lambda: self.canvas.zoom(1.25), t("zoom_in"), "Ctrl++", "Ctrl+=")
        self.percent.setMinimumWidth(66)
        self.fit_button = control(t("fit_image"), self.canvas.fit, t("fit_image"), "Ctrl+0")
        if preview.example.focus:
            self.mark = control(t("mark_control"), self.canvas.set_marked, t("mark_control"))
            self.mark.setCheckable(True)
            self.mark.setChecked(True)
        row.addStretch()
        close = translator(preview.example.lang)("close")
        control(close, self.accept, close)
        self.canvas.zoomed.connect(self._level)
        screen = preview.screen().availableGeometry()
        self.resize(min(int(screen.width() * .91), max(680, preview.pixmap.width() + 36)),
                    min(int(screen.height() * .89), max(410, preview.pixmap.height() + 88)))

    def _level(self, scale):
        self.percent.setText(f"{round(scale * 100)}%")
        self.smaller.setEnabled(scale > .05)
        self.larger.setEnabled(scale < 4)
