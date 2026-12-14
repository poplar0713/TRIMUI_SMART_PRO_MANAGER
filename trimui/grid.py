"""A virtualized game shelf. Load only visible images, with a bounded cache."""
from collections import OrderedDict
from dataclasses import dataclass
from datetime import datetime
from functools import partial
from pathlib import Path

from PySide6.QtCore import QAbstractListModel, QModelIndex, QRect, QSize, Qt, QThreadPool, QTimer
from PySide6.QtGui import QColor, QFont, QPainter, QPainterPath, QPen, QPixmap
from PySide6.QtWidgets import QListView, QStyle, QStyledItemDelegate

from .design import LILAC, MINT, MUTED, console, icon, pretty_size
from .images import read_image
from .jobs import Task
from .library import Game
from .transfer import Backup


@dataclass(frozen=True)
class Entry:
    game: Game
    root: Path
    backup: Backup | None = None
    alias: str = ""
    starred: bool = False
    source: Path | None = None
    local_cover: Path | None = None
    status: str = ""

    @property
    def library_key(self):
        return str(self.source) if self.source else self.game.rom

    @property
    def title(self):
        return self.alias or self.game.title

    @property
    def cover(self):
        return self.local_cover or (self.root / self.game.cover if self.game.cover else None)

    @property
    def date(self):
        if self.backup:
            return datetime.fromisoformat(self.backup.created).strftime("%Y-%m-%d   %H:%M:%S")
        return ""


class Entries(QAbstractListModel):
    def __init__(self, parent):
        super().__init__(parent)
        self.items = []

    def rowCount(self, parent=QModelIndex()):
        return 0 if parent.isValid() else len(self.items)

    def replace(self, items):
        self.beginResetModel()
        self.items = items
        self.endResetModel()

    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid():
            return None
        entry = self.items[index.row()]
        if role in (Qt.DisplayRole, Qt.AccessibleTextRole):
            name = ("★ " if entry.starred else "") + entry.title + " · " + entry.game.system
            return name + (" · " + entry.status if entry.status else "")
        if role == Qt.ToolTipRole:
            return entry.game.rom + ("\n" + entry.status if entry.status else "")
        return None


class Tiles(QStyledItemDelegate):
    def __init__(self, view):
        super().__init__(view)
        self.view = view
        self.disk = icon("save", MINT)
        self.consoles = [console(3, False, c) for c in (LILAC, "#81a7f8", MINT, "#eeab82")]

    def sizeHint(self, option, index):
        return self.view.gridSize()

    def paint(self, painter, option, index):
        item = self.view.entries.items[index.row()]
        game = item.game
        rect = option.rect.adjusted(0, 2, -14, -14)
        description = 92 if item.backup or item.source else 69
        art = rect.adjusted(1, 1, -1, -description)
        active = option.state & (QStyle.State_MouseOver | QStyle.State_Selected)
        painter.save()
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.SmoothPixmapTransform)
        path = QPainterPath()
        path.addRoundedRect(rect.toRectF(), 11, 11)
        painter.setClipPath(path)
        painter.fillPath(path, QColor("#2b2a41" if active else "#1c202e"))
        image = self.view.thumbnail(item.cover)
        painter.fillRect(art, QColor("#10121a"))
        if image:
            # Preserve the whole cover. Use a dim, soft edge for letterboxed art.
            dest = QRect(image.rect())
            dest.setSize(image.size().scaled(art.size(), Qt.KeepAspectRatio))
            dest.moveCenter(art.center())
            if dest.width() < art.width() - 2 or dest.height() < art.height() - 2:
                painter.setOpacity(0.29)
                painter.drawPixmap(art, image.scaled(8, 6, Qt.IgnoreAspectRatio, Qt.SmoothTransformation))
                painter.setOpacity(1.0)
            painter.drawPixmap(dest, image)
        else:
            slot = sum(map(ord, game.system)) % 4
            painter.fillRect(art, QColor(["#2a2745", "#222d4b", "#19363a", "#3c2a34"][slot]))
            for y in range(art.y() + 8, art.bottom(), 14):
                for x in range(art.x() + 8, art.right(), 14):
                    painter.fillRect(x, y, 2, 2, QColor(255, 255, 255, 22))
            box = QRect(0, 0, 152, 72)
            box.moveCenter(art.center())
            painter.drawPixmap(box, self.consoles[slot])
        x, y, w = rect.x() + 13, art.bottom() + 7, rect.width() - 26

        def field(left, top, width, height):
            return QStyle.visualRect(option.direction, rect, QRect(left, top, width, height))

        if item.starred:
            self.line(painter, field(x, y, 22, 25), "★", "#ffca85", 17, True)
        offset = 22 if item.starred else 0
        self.line(painter, field(x+offset, y, w-offset, 25), item.title, "#f3f4fc", 15, True)
        self.line(painter, field(x, y + 29, w - (98 if game.saves else 78), 21),
                  game.system, "#c3adff", 12, True)
        if game.saves:
            self.disk.paint(painter, field(x + w - 94, y + 32, 15, 15))
        self.line(painter, field(x + w - 78, y + 29, 78, 21), pretty_size(game.size),
                  MUTED, 12, False, Qt.AlignRight)
        if item.backup or item.source:
            self.line(painter, field(x, y + 51, w, 20), item.status or item.date, MINT, 12)
        elif item.status:
            # Keep the warning legible over light as well as dark cover art.
            width = min(w, painter.fontMetrics().horizontalAdvance(item.status) + 30)
            badge = field(x, art.top() + 9, width, 25)
            painter.setPen(Qt.NoPen)
            painter.setBrush(QColor("#49301b"))
            painter.drawRoundedRect(badge, 6, 6)
            self.line(painter, badge, item.status, "#ffda9f", 12, True, Qt.AlignHCenter)
            painter.setBrush(Qt.NoBrush)
        painter.setClipping(False)
        painter.setPen(QPen(QColor(LILAC if active else "#2d3142"), 2 if active else 1))
        painter.drawPath(path)
        painter.restore()

    @staticmethod
    def line(painter, rect, text, color, size, bold=False, align=Qt.AlignLeft):
        font = QFont(painter.font())
        font.setPixelSize(size)
        font.setWeight(QFont.DemiBold if bold else QFont.Normal)
        painter.setFont(font)
        painter.setPen(QColor(color))
        text = painter.fontMetrics().elidedText(text, Qt.ElideRight, rect.width())
        painter.drawText(rect, Qt.AlignVCenter | align, text)


class Grid(QListView):
    def __init__(self):
        super().__init__(objectName="grid")
        self.entries = Entries(self)
        self.pool = QThreadPool(self)
        self.pool.setMaxThreadCount(3)
        self.cache = OrderedDict()
        self.pending = set()
        self.generation = 0
        self.setModel(self.entries)
        self.setViewMode(QListView.IconMode)
        self.setMovement(QListView.Static)
        self.setResizeMode(QListView.Adjust)
        self.setUniformItemSizes(True)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.setVerticalScrollMode(QListView.ScrollPerPixel)
        self.setMouseTracking(True)
        self.viewport().setCursor(Qt.PointingHandCursor)
        self.setGridSize(QSize(221, 215))
        self.setItemDelegate(Tiles(self))
        self.repaint_timer = QTimer(self, singleShot=True, interval=24)
        self.repaint_timer.timeout.connect(self.viewport().update)

    def clear_cache(self):
        self.pool.clear()
        self.pending.clear()
        self.cache.clear()
        self.generation += 1

    def thumbnail(self, path):
        if not path:
            return None
        if path in self.cache:
            self.cache.move_to_end(path)
            return self.cache[path]
        if path not in self.pending and len(self.pending) < 40:
            self.pending.add(path)
            self.pool.start(Task(partial(read_image, path), partial(self.loaded, path, self.generation)))
        return None

    def loaded(self, path, generation, image, error):
        if generation == self.generation:
            self.pending.discard(path)
            self.cache[path] = QPixmap.fromImage(image) if image else None
            if len(self.cache) > 144:
                self.cache.popitem(last=False)
            if not self.repaint_timer.isActive():
                self.repaint_timer.start()

    def refresh_size(self):
        width = self.viewport().width()
        columns = max(1, width // 216)
        tile = max(1, (width - 1) // columns)
        extra = 23 if self.entries.items and (self.entries.items[0].backup or self.entries.items[0].source) else 0
        self.setGridSize(QSize(tile, round((tile - 14) * 0.64) + 85 + extra))

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.refresh_size()
