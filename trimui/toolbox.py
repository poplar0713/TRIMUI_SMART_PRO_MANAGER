"""Management shortcuts kept off the library screen."""
from functools import partial
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QCheckBox, QFileDialog, QFrame, QGridLayout, QHBoxLayout, QLineEdit,
                               QListWidget, QListWidgetItem, QPushButton, QScrollArea, QSizePolicy,
                               QVBoxLayout, QWidget)

from . import snapshots
from .dashboard import duration
from .design import Combo, LILAC, MINT, button, icon, label, pretty_size
from .dialogs import Panel
from .jobs import submit
from .reading import TextSize
from .tool_art import tool_art


class Tools(QWidget):
    """Two columns of tools, with readable labels even while the SD card is absent."""

    def __init__(self, manager):
        super().__init__()
        self.manager = manager
        layout = QVBoxLayout(self)
        layout.setContentsMargins(26, 20, 26, 18)
        layout.setSpacing(16)
        heading = QHBoxLayout()
        self.heading = label("", "heading")
        heading.addWidget(self.heading, 1)
        self.zoom = TextSize(self)
        heading.addWidget(self.zoom)
        layout.addLayout(heading)

        self.scroll = QScrollArea()
        self.scroll.setFrameShape(QFrame.NoFrame)
        self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        layout.addWidget(self.scroll, 1)
        self.sheet = QWidget()
        self.scroll.setWidget(self.sheet)
        self.grid = QGridLayout(self.sheet)
        self.grid.setContentsMargins(0, 0, 0, 0)
        self.grid.setSpacing(14)
        self.tiles = {}
        self.columns = 2
        self.marks = {}
        for i, key in enumerate(("organize", "artwork", "storage", "snapshots", "inspect", "lists",
                                 "device_info", "wireless")):
            tile = QPushButton()
            tile.setCursor(Qt.PointingHandCursor)
            tile.setStyleSheet("""
                QPushButton {background:#212638; border:1px solid #444d67; border-radius:13px; padding:0;}
                QPushButton:hover {background:#2b3047; border-color:#a893ed;}
                QPushButton:focus {border:2px solid #c6adff; background:#302c4c;}
                QPushButton:pressed {background:#3c3458;}
                QPushButton:disabled {background:#1c2030; border:1px dashed #555e78;}
                QLabel {background:transparent;}
            """)
            box = QVBoxLayout(tile)
            box.setContentsMargins(18, 10, 18, 12)
            box.setSpacing(9)
            box.addStretch()
            top = QHBoxLayout()
            top.setSpacing(12)
            art = label()
            art.setPixmap(tool_art(key))
            art.setFixedSize(56, 48)
            top.addWidget(art)
            title = label("", wrap=True)
            title.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)
            top.addWidget(title, 1)
            mark = label()
            mark.setFixedSize(22, 22)
            top.addWidget(mark)
            self.marks[key] = mark
            box.addLayout(top)
            desc = label("", wrap=True)
            desc.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)
            box.addWidget(desc)
            box.addStretch()
            for child in tile.findChildren(QWidget):
                child.setAttribute(Qt.WA_TransparentForMouseEvents)
            tile.clicked.connect(lambda checked=False, k=key: manager.tool(k))
            tile.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Expanding)
            self.tiles[key] = tile, title, desc
            self.grid.addWidget(tile, i // 2, i % 2)
            self.grid.setRowStretch(i // 2, 1)
            self.grid.setColumnStretch(i % 2, 1)
        status = QHBoxLayout()
        status.setSpacing(10)
        self.status_icon = label()
        status.addWidget(self.status_icon)
        self.foot = label("", wrap=True)
        self.foot.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        self.foot.setStyleSheet("color:#d2d9ef;font-size:15px;")
        status.addWidget(self.foot, 1)
        layout.addLayout(status)
        self.zoom.changed.connect(self._style_text)
        self._style_text(0)

    def _style_text(self, step):
        for tile, title, desc in self.tiles.values():
            title.setStyleSheet(f"font-size:{20 + 2*step}px; font-weight:700; color:#fbfaff;")
            desc.setStyleSheet(f"font-size:{16 + 2*step}px; color:#d9dff3;")
        self._fit_rows()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._fit_rows()

    def _fit_rows(self):
        # Measure independently of previous fixed heights. Wide translated
        # words should expand the tile rather than clip or shrink the text.
        def measure(widget, space):
            return widget.fontMetrics().boundingRect(
                0, 0, space, 0, Qt.TextWordWrap, widget.text())

        available = max(570, self.scroll.width() - 14)
        width = (available - self.grid.spacing()) // 2 - 40
        # The illustration, spacing and arrow take 102 px of the title row.
        single = any(measure(title, width - 102).width() > width - 102 or
                     measure(desc, width).width() > width for _, title, desc in self.tiles.values())
        columns = 1 if single else 2
        if columns != self.columns:
            self.columns = columns
            for row in range(len(self.tiles)):
                self.grid.setRowMinimumHeight(row, 0)
                self.grid.setRowStretch(row, 0)
            self.grid.setColumnStretch(1, int(columns == 2))
            for i, (tile, _, _) in enumerate(self.tiles.values()):
                self.grid.removeWidget(tile)
                self.grid.addWidget(tile, i // columns, i % columns)
                self.grid.setRowStretch(i // columns, 1)
        if single:
            width = available - 40
        tiles = list(self.tiles.values())
        height = 0
        for i in range(0, len(tiles), columns):
            row = tiles[i:i + columns]
            head = max(48, *(measure(title, width - 102).height() for _, title, _ in row))
            body = max(measure(desc, width).height() for _, _, desc in row) + 2
            for _, title, desc in row:
                title.setFixedHeight(head)
                desc.setFixedHeight(body)
                desc.setAlignment(Qt.AlignLeading | Qt.AlignTop)
            self.grid.setRowMinimumHeight(i // columns, head + body + 36)
            height += head + body + 36 + self.grid.spacing()
        self.sheet.setMinimumHeight(height - self.grid.spacing())

    def localize(self):
        m, t = self.manager, self.manager.t
        self.heading.setText(t("toolbox"))
        self.zoom.localize(m.lang)
        if m.capturing or m.scan_busy or m.initial or not m.root:
            hint = t("working" if m.capturing else "scanning" if m.scan_busy else
                     "checking" if m.initial else "need_card")
        elif not m.data:
            hint = t("pc_failed")
        else:
            hint = f'{t("folder")}    ·    {m.vault}'
        self.foot.setText(hint)
        self.foot.setToolTip(hint)
        folder = m.root and m.data and not m.scan_busy
        self.status_icon.setPixmap(icon("folder" if folder else "info", MINT if folder else "#ffd38c").pixmap(21))
        arrow = "back" if m.lang == "ar" else "forward"
        for key, (tile, title, desc) in self.tiles.items():
            if key == "inspect":
                from . import inspector
                title.setText(inspector.title(m.lang))
                desc.setText(inspector.hint(m.lang))
            elif key == "lists":
                from .game_lists import list_text
                from .cache_text import cache_text
                title.setText(list_text(m.lang, "title"))
                desc.setText(cache_text(m.lang, "intro"))
            else:
                title.setText(t(key))
                desc.setText(t(key + "_hint"))
            enabled = not m.capturing and (key in ("device_info", "wireless", "inspect") or bool(
                m.root and not m.scan_busy and (key != "organize" or m.data)))
            tile.setEnabled(enabled)
            tile.setAccessibleName(title.text())
            tile.setAccessibleDescription(desc.text() if enabled else hint)
            tile.setToolTip("" if enabled else hint)
            self.marks[key].setPixmap(icon(arrow if enabled else "lock",
                                           LILAC if enabled else "#ffd38c").pixmap(22))
        self._fit_rows()


class Trends(Panel):
    def __init__(self, manager):
        t = manager.t
        super().__init__(manager, t("period"), 560)
        self.manager = manager
        self.resize(690, 480)
        row = QHBoxLayout()
        row.addWidget(label(t("period"), "section"))
        row.addStretch()
        self.days = Combo()
        for n in (7, 30, 90, 365):
            self.days.addItem(t("period_days", n=n), n)
        row.addWidget(self.days)
        self.body.addLayout(row)
        self.summary = label("", "badge", True)
        self.body.addWidget(self.summary)
        self.items = QListWidget()
        self.body.addWidget(self.items, 1)
        self.body.addWidget(label(t("period_hint") if manager.data else t("pc_failed"), "note", True))
        self.body.addWidget(button(t("close"), self.accept), 0, Qt.AlignRight)
        self.days.currentIndexChanged.connect(self.populate)
        self.populate()

    def populate(self):
        entries = {e.game.rom: e for e in self.manager.games}
        rows = self.manager.shelf.period((e.game for e in entries.values()), self.days.currentData())
        seconds = sum(s for s, _ in rows.values())
        count = sum(n for _, n in rows.values())
        text = f'{self.t("playtime")}   +{duration(seconds)}      ·      {self.t("launches")}   +{count}'
        self.summary.setText(text if rows else self.t("recent_period"))
        self.items.clear()
        for rom, (s, n) in sorted(rows.items(), key=lambda pair: pair[1], reverse=True):
            entry = entries[rom]
            item = QListWidgetItem(f"+{duration(s)}      +{n}     ·     {entry.game.system}    {entry.title}")
            item.setToolTip(rom)
            self.items.addItem(item)


class SaveHistory(Panel):
    def __init__(self, manager):
        t = manager.t
        super().__init__(manager, t("snapshots"), 620)
        self.resize(730, min(620, manager.screen().availableGeometry().height()-80))
        self.manager = manager
        self.operation = None
        self.busy = True
        self.body.addWidget(label(t("snapshots"), "section"))
        self.body.addWidget(label(t("snap_hint"), "muted", True))
        self.auto = QCheckBox(t("auto_save"))
        self.auto.setChecked(manager.auto_enabled())
        self.auto.toggled.connect(lambda on: manager.settings.setValue(manager.auto_key(), on))
        self.body.addWidget(self.auto)
        self.body.addWidget(label(str(manager.vault / "Save History"), "note", True))
        row = QHBoxLayout()
        self.search = QLineEdit()
        self.search.setPlaceholderText(t("search"))
        self.search.setClearButtonEnabled(True)
        self.search.textChanged.connect(self.filter)
        row.addWidget(self.search, 1)
        self.now = button(t("capture"), self.capture, "primary", "save")
        row.addWidget(self.now)
        self.body.addLayout(row)
        self.items = QListWidget()
        self.items.setUniformItemSizes(True)
        self.body.addWidget(self.items, 1)
        self.detail = label(t("loading"), "note", True)
        self.body.addWidget(self.detail)
        row = QHBoxLayout()
        self.export = button(t("export_save"), self.export_file)
        self.restore = button(t("restore_save"), self.recover)
        self.close_btn = button(t("close"), self.reject)
        row.addWidget(self.export)
        row.addWidget(self.restore)
        row.addStretch()
        row.addWidget(self.close_btn)
        self.body.addLayout(row)
        self.items.currentItemChanged.connect(self.select)
        self.select()
        self.now.setEnabled(False)
        self.close_btn.setEnabled(False)
        submit(partial(snapshots.versions, manager.vault, manager.token), self.loaded)

    def loaded(self, versions, error):
        self.busy = False
        self.close_btn.setEnabled(True)
        self.now.setEnabled(not error)
        self.detail.setText(self.t("err_io") if error else self.t("no_backup") if not versions else "")
        for v in versions or []:
            prefix = f'[{self.t("shared")}]  ' if v.shared else ""
            item = QListWidgetItem(f'{v.stamp[:19].replace("T"," ")}     {prefix}{Path(v.name).name}     ·     {pretty_size(v.size)}')
            item.setData(Qt.UserRole, v)
            self.items.addItem(item)
        self.filter()

    def filter(self):
        term = self.search.text().strip().casefold()
        first = None
        for i in range(self.items.count()):
            item = self.items.item(i)
            v = item.data(Qt.UserRole)
            item.setHidden(term not in (v.name+" "+v.rom).casefold())
            if not item.isHidden() and first is None:
                first = item
        self.items.setCurrentItem(first)

    def select(self):
        item = self.items.currentItem()
        self.version = item.data(Qt.UserRole) if item else None
        self.export.setEnabled(bool(item))
        self.restore.setEnabled(bool(item and not self.version.shared))
        if item or self.items.count():
            self.detail.setText(self.version.name if item else self.t("empty"))

    def capture(self):
        m = self.manager
        self.operation = lambda progress: snapshots.capture(m.root, m.token, [e.game for e in m.games], m.vault)
        self.accept()

    def recover(self):
        m, v = self.manager, self.version
        if not v or v.shared:
            return
        panel = Panel(self, self.t("restore_save"), 480)
        panel.body.addWidget(label(v.stamp+"\n"+v.rom+"\n"+v.name, "badge", True))
        panel.body.addWidget(label(self.t("replace"), "", True))
        panel.actions(self.t("restore_save"))
        if panel.exec():
            self.operation = partial(snapshots.restore, m.root, m.token, m.vault, v)
            self.accept()

    def export_file(self):
        m, v = self.manager, self.version
        if v:
            name, _ = QFileDialog.getSaveFileName(self, self.t("export_save"), Path(v.name).name)
            if name:
                self.operation = partial(snapshots.export, m.root, m.token, m.vault, v, Path(name))
                self.accept()

    def reject(self):
        if not self.busy:
            super().reject()
