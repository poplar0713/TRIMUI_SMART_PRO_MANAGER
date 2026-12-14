"""Manage the backup destination and the PC library's linked originals together."""
from __future__ import annotations

import json
from pathlib import Path
import sys

from PySide6.QtCore import QSettings, Qt
from PySide6.QtGui import QColor, QFont
from PySide6.QtWidgets import (
    QFileDialog, QFrame, QHeaderView, QHBoxLayout, QLabel, QLineEdit,
    QSizePolicy, QStackedWidget, QTreeWidget, QTreeWidgetItem, QVBoxLayout,
)

from . import pc_library as pc, transfer as tx
from .design import Combo, LILAC, MINT, button, icon, label
from .dialogs import Panel, message


def registered(settings):
    try:
        data = json.loads(settings.value("pc/paths", "{}"))
        return {k: v for k, v in data.items() if isinstance(k, str) and isinstance(v, str)}
    except (ValueError, AttributeError, TypeError):
        return {}


def local_paths(event):
    if not event.possibleActions() & Qt.CopyAction:
        return []
    return [Path(url.toLocalFile()) for url in event.mimeData().urls() if url.isLocalFile()]


def accept_copy(event):
    # Never acknowledge a move. File managers may delete their source on success.
    event.setDropAction(Qt.CopyAction)
    event.accept()


class FolderPath(QLabel):
    """Keep both the drive and final directory visible in a narrow window."""
    def __init__(self):
        super().__init__()
        self.setTextFormat(Qt.PlainText)
        self.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        self.setLayoutDirection(Qt.LeftToRight)
        self.full_path = ""

    def show_path(self, path):
        self.full_path = str(path)
        self.setToolTip(self.full_path)
        self.setAccessibleName(self.full_path)
        self._fit()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._fit()

    def _fit(self):
        self.setText(self.fontMetrics().elidedText(self.full_path, Qt.ElideMiddle, self.width()))


class LibraryFolders(Panel):
    """Keep both choices local to the dialog until the user saves."""
    def __init__(self, manager, paths=()):
        t = manager.lt
        super().__init__(manager, t("manage_folders"), 630)
        self.owner = manager
        self.t = t
        self.vault = manager.vault
        self.sources = registered(manager.settings)
        self.setAcceptDrops(True)
        self.resize(min(748, self.screen().availableGeometry().width() - 42),
                    min(622, self.screen().availableGeometry().height() - 56))
        self.body.setContentsMargins(22, 20, 22, 20)
        self.body.setSpacing(14)
        self.setStyleSheet("""
            QFrame#folderSection {background:#191d2a; border:1px solid #343b54; border-radius:12px;}
            QFrame#folderSection QLabel {background:transparent;}
            QFrame#folderSection QLabel#number {background:#312946;}
            QFrame#folderSection QLineEdit, QTreeWidget, QLabel#dropHint {
                background:#121622; border:1px solid #39405b; border-radius:7px;}
            QFrame#folderSection QLabel#dropHint {background:#121622; border-style:dashed; color:#bbc2d9;}
            QFrame#folderSection QPushButton#link:disabled {color:#788098; background:transparent;}
            QTreeWidget {padding:4px; outline:none;}
            QTreeWidget::item {padding:7px; border-bottom:1px solid #262b3e;}
            QTreeWidget::item:selected {background:#403961;}
        """)
        backup, head = self._section("drive", t("folder"), MINT)
        self.reset = button(t("default_vault"), lambda: self.set_vault(pc.DEFAULT_VAULT), "link")
        head.addWidget(self.reset)
        backup.addWidget(label(t("vault_help"), "muted", True))
        row = QHBoxLayout()
        self.path = QLineEdit(readOnly=True)
        self.path.setLayoutDirection(Qt.LeftToRight)
        self.path.setAccessibleName(t("folder"))
        row.addWidget(self.path, 1)
        self.change = button(t("change"), self.choose_vault, symbol="folder")
        row.addWidget(self.change)
        backup.addLayout(row)
        self._show_vault()

        games, head = self._section("games", t("pc_games"), LILAC, stretch=1)
        self.count = label("", "number")
        head.insertWidget(2, self.count)
        self.remove = button(t("unlink"), self.unlink, "link")
        head.addWidget(self.remove)
        games.addWidget(label(t("pc_games_help"), "muted", True))
        controls = QHBoxLayout()
        self.system = Combo()
        self.system.setAccessibleName(t("system"))
        self.system.addItem(t("detect_system"), "")
        for name in sorted(pc.FORMATS):
            self.system.addItem(name, name)
        self.system.setSizeAdjustPolicy(Combo.AdjustToMinimumContentsLengthWithIcon)
        self.system.currentTextChanged.connect(self.system.setToolTip)
        self.system.setToolTip(self.system.currentText())
        controls.addWidget(self.system, 1)
        controls.addWidget(button(t("add_files"), self.files, symbol="plus"))
        controls.addWidget(button(t("add_folder"), self.folder, symbol="folder"))
        games.addLayout(controls)
        self.stack = QStackedWidget()
        empty = label(t("empty_sources"), "dropHint", True)
        empty.setAlignment(Qt.AlignCenter)
        self.stack.addWidget(empty)
        self.list = QTreeWidget()
        self.list.setAccessibleName(t("pc_games"))
        self.list.setColumnCount(2)
        self.list.setHeaderHidden(True)
        self.list.setRootIsDecorated(False)
        self.list.header().setStretchLastSection(False)
        self.list.header().setSectionResizeMode(0, QHeaderView.Stretch)
        self.list.header().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.list.header().setResizeContentsPrecision(16)
        self.list.setSelectionMode(QTreeWidget.ExtendedSelection)
        self.list.setTextElideMode(Qt.ElideMiddle)
        self.list.setUniformRowHeights(True)
        self.list.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.list.itemSelectionChanged.connect(self._selection)
        self.stack.addWidget(self.list)
        games.addWidget(self.stack, 1)
        self.save = self.actions(t("save_folders"))
        self.add(paths)

    def _section(self, symbol, title, color, stretch=0):
        panel = QFrame(objectName="folderSection")
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(18, 10, 18, 17)
        layout.setSpacing(10)
        head = QHBoxLayout()
        head.setSpacing(9)
        mark = label()
        mark.setPixmap(icon(symbol, color).pixmap(22, 22))
        head.addWidget(mark)
        head.addWidget(label(title, "section"))
        head.addStretch()
        layout.addLayout(head)
        self.body.addWidget(panel, stretch)
        return layout, head

    def _show_vault(self):
        self.path.setText(str(self.vault))
        self.path.setToolTip(str(self.vault))
        self.path.setCursorPosition(0)
        self.reset.setEnabled(self.vault != pc.DEFAULT_VAULT)

    def _error(self, exc):
        key = getattr(exc, "code", "")
        reason = self.t(key if key in ("folder_overlap", "card_folder") else
                        "err_unsafe" if key == "unsafe" else "err_io")
        detail = getattr(exc, "detail", str(exc))
        message(self, self.t("error"), reason + "\n\n" + detail, True)

    def choose_vault(self):
        path = QFileDialog.getExistingDirectory(self, self.t("folder"), str(self.vault))
        if path:
            self.set_vault(Path(path))

    def set_vault(self, path):
        try:
            self.vault = pc.validate_vault(path, self.sources, self.owner.root)
        except (tx.TransferError, OSError) as exc:
            self._error(exc)
            return
        self._show_vault()

    def files(self):
        self.add(QFileDialog.getOpenFileNames(self, self.t("add_files"))[0])

    def folder(self):
        path = QFileDialog.getExistingDirectory(self, self.t("add_folder"))
        if path:
            self.add([path])

    def dragEnterEvent(self, event):
        if local_paths(event):
            accept_copy(event)

    def dropEvent(self, event):
        if paths := local_paths(event):
            accept_copy(event)
            self.add(paths)

    def _selection(self):
        self.remove.setEnabled(bool(self.list.selectedItems()))

    def unlink(self):
        for item in self.list.selectedItems():
            self.sources.pop(item.text(0), None)
        self._refresh()

    def add(self, paths):
        try:
            new = [pc.validate_source(Path(raw), self.vault, explain=True) for raw in paths]
        except (tx.TransferError, OSError) as exc:
            self._error(exc)
        else:
            for path in new:
                self.sources[str(path)] = self.system.currentData()
        self._refresh()

    def _refresh(self):
        self.list.clear()
        path_font = QFont("Segoe UI") if sys.platform == "win32" else QFont()
        rows = []
        for path, system in self.sources.items():
            item = QTreeWidgetItem([path, system or self.t("detect_system")])
            item.setToolTip(0, path)
            item.setFont(0, path_font)
            item.setForeground(1, QColor(LILAC))
            item.setTextAlignment(1, Qt.AlignCenter)
            rows.append(item)
        self.list.addTopLevelItems(rows)
        self.stack.setCurrentIndex(int(bool(self.sources)))
        self.remove.setVisible(bool(self.sources))
        self.count.setText(str(len(self.sources)))
        self._selection()

    def accept(self):
        settings = self.owner.settings
        try:
            # A card may have been inserted since the folder picker closed.
            if self.vault != self.owner.vault:
                pc.validate_vault(self.vault, self.sources, self.owner.root)
        except (tx.TransferError, OSError) as exc:
            self._error(exc)
            return
        values = {"vault": str(self.vault), "pc/paths": json.dumps(self.sources, ensure_ascii=False)}
        old = {key: settings.value(key) for key in values}
        for key, value in values.items():
            settings.setValue(key, value)
        settings.sync()
        if settings.status() != QSettings.NoError:
            for key, value in old.items():
                if value is None:
                    settings.remove(key)
                else:
                    settings.setValue(key, value)
            settings.sync()
            message(self, self.t("error"), self.t("folder_failure"), True)
            return
        super().accept()
