"""Management shortcuts kept off the library screen."""
from functools import partial
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QCheckBox, QFileDialog, QGridLayout, QHBoxLayout, QLineEdit,
                               QListWidget, QListWidgetItem, QPushButton, QSizePolicy, QVBoxLayout, QWidget)

from . import snapshots
from .dashboard import duration
from .design import Combo, LILAC, MINT, button, icon, label, pretty_size
from .dialogs import Panel
from .jobs import submit


class Tools(QWidget):
    def __init__(self, manager):
        super().__init__()
        self.manager = manager
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 28)
        layout.setSpacing(18)
        self.heading = label("", "heading")
        layout.addWidget(self.heading)
        grid = QGridLayout()
        grid.setSpacing(14)
        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)
        self.tiles = {}
        for i, (key, symbol) in enumerate((
            ("organize", "star"), ("artwork", "artwork"), ("storage", "drive"),
            ("snapshots", "save"), ("device_info", "console"), ("wireless", "wifi")
        )):
            tile = QPushButton()
            tile.setCursor(Qt.PointingHandCursor)
            tile.setStyleSheet("""
                QPushButton {background:#1c2030; border:1px solid #32384c; border-radius:12px;}
                QPushButton:hover, QPushButton:focus {background:#2b2841; border-color:#af95f3;}
                QPushButton:disabled {background:#191c28;}
                QLabel:disabled {color:#82899f;}
            """)
            box = QVBoxLayout(tile)
            box.setContentsMargins(18, 12, 18, 12)
            box.setSpacing(6)
            box.addStretch()
            top = QHBoxLayout()
            mark = label()
            mark.setPixmap(icon(symbol, (LILAC, MINT, "#ffca85")[i % 3]).pixmap(22))
            title = label("", "section")
            top.addWidget(mark)
            top.addSpacing(5)
            top.addWidget(title, 1)
            top.addWidget(label("›", "section"))
            box.addLayout(top)
            desc = label("", "muted", True)
            box.addWidget(desc)
            box.addStretch()
            for child in tile.findChildren(QWidget):
                child.setAttribute(Qt.WA_TransparentForMouseEvents)
            tile.clicked.connect(lambda checked=False, k=key: manager.tool(k))
            tile.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
            self.tiles[key] = tile, title, desc
            grid.addWidget(tile, i//2, i%2)
            grid.setRowStretch(i//2, 1)
        layout.addLayout(grid, 1)
        self.foot = label("", "note", True)
        layout.addWidget(self.foot)

    def localize(self):
        m, t = self.manager, self.manager.t
        self.heading.setText(t("toolbox"))
        for key, (tile, title, desc) in self.tiles.items():
            title.setText(t(key))
            desc.setText(t(key+"_hint"))
            tile.setAccessibleName(t(key))
            tile.setAccessibleDescription(desc.text())
            tile.setEnabled(key in ("device_info", "wireless") or bool(
                m.root and not m.scan_busy and (key != "organize" or m.data)))
        if m.scan_busy or m.initial or not m.root:
            hint = t("scanning" if m.scan_busy else "checking" if m.initial else "connect")
        elif not m.data:
            hint = t("pc_failed")
        else:
            hint = f'{t("folder")}    ·    {m.vault}'
        self.foot.setText(hint)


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
