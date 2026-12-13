"""Pick missing covers from the card, a PC file, or an opt-in Libretro search."""
from functools import partial
from html import escape
from pathlib import Path
from threading import Event

from PySide6.QtCore import QSignalBlocker, Qt, QTimer
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QDialog, QFileDialog, QHBoxLayout, QLineEdit, QListWidget, QListWidgetItem,
    QSizePolicy, QVBoxLayout, QWidget,
)

from . import art_catalog as art, dialogs, transfer
from .art_text import TEXT
from .design import Combo, button, label
from .i18n import LANGUAGES, translator
from .inspect_text import tr
from .jobs import submit
from .library import IMAGES
from .network import failure_key


class ArtworkDialog(QDialog):
    def __init__(self, root, games, lang, parent=None, *, game=None):
        super().__init__(parent)
        self.root, self.token = root, getattr(parent, "token", None)
        self.changed = self.saving = self.closed = False
        self.missing = {g.rom: g for g in games if not g.cover}
        self.options, self.checked, self.hashes, self.certain = {}, set(), {}, set()
        self.lang = lang
        self.search_cancel = Event()
        self.preview_id = 0
        self.finished.connect(self._closed)
        if parent is not None:
            self.finished.connect(self.deleteLater)
        self.code = list(LANGUAGES).index(lang)
        self.t = translator(lang)
        self.setWindowTitle(self.tr_art("heading"))
        self.setWindowFlag(Qt.WindowContextHelpButtonHint, False)
        self.resize(848, min(self.screen().availableGeometry().height() - 60, 620))
        layout = QVBoxLayout(self)
        layout.setContentsMargins(22, 16, 22, 16)
        layout.setSpacing(10)
        heading = QHBoxLayout()
        heading.addWidget(label(self.windowTitle(), "section"))
        self.count = label(str(len(self.missing)), "number")
        heading.addWidget(self.count)
        heading.addStretch()
        layout.addLayout(heading)
        self.panel = QWidget()
        layout.addWidget(self.panel, 1)
        panel = QVBoxLayout(self.panel)
        panel.setContentsMargins(0, 0, 0, 0)
        panel.setSpacing(8)
        panel.addWidget(label(self.tr_art("local"), "muted", True))
        filters = QHBoxLayout()
        self.system = Combo()
        self.system.addItem(self.t("all"), "")
        for code in sorted({g.system for g in self.missing.values()}):
            self.system.addItem(code, code)
        if game and game.rom in self.missing:
            self.system.setCurrentText(game.system)
        self.search = QLineEdit()
        self.search.setPlaceholderText(self.t("search_activity"))
        self.search.setClearButtonEnabled(True)
        self.kind = Combo()
        for kind in art.KINDS:
            self.kind.addItem(self.tr_art(kind), kind)
        self.lookup = button(self.tr_art("web"), self._online, symbol="search")
        filters.addWidget(self.system)
        filters.addWidget(self.search, 1)
        filters.addWidget(self.kind)
        filters.addWidget(self.lookup)
        panel.addLayout(filters)
        self.notice = label("", "note", True)
        panel.addWidget(self.notice)
        center = QHBoxLayout()
        self.listing = QListWidget()
        self.listing.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.listing.setTextElideMode(Qt.ElideRight)
        self.listing.setUniformItemSizes(True)
        center.addWidget(self.listing, 1)
        right = QVBoxLayout()
        self.image = label("", "muted", True)
        self.image.setAlignment(Qt.AlignCenter)
        self.image.setStyleSheet("background:#191d2a;border-radius:8px;padding:6px;")
        self.image.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Ignored)
        self.image.setMinimumSize(260, 118)
        right.addWidget(self.image, 1)
        self.choice = Combo()
        self.choice.setFixedWidth(284)
        self.choice.setSizeAdjustPolicy(Combo.AdjustToMinimumContentsLengthWithIcon)
        self.retry = button(tr(lang, "retry"), self._preview, "link", "refresh")
        self.retry.hide()
        self.file = button(self.tr_art("pc"), self._browse, symbol="folder")
        right.addWidget(self.choice)
        right.addWidget(self.retry)
        right.addWidget(self.file)
        center.addLayout(right)
        panel.addLayout(center, 1)
        mark = QHBoxLayout()
        self.mark = button(self.tr_art("check"), lambda: self._select(True), "link")
        self.clear = button(self.tr_art("clear"), lambda: self._select(False), "link")
        mark.addWidget(self.mark)
        mark.addWidget(self.clear)
        mark.addStretch()
        panel.addLayout(mark)

        self.status = label(self.tr_art("index"), "badge", True)
        layout.addWidget(self.status)
        actions = QHBoxLayout()
        self.dismiss = button(self.t("close"), self.reject)
        self.save = button("", self._save, "primary", "save")
        self.save.setAutoDefault(False)
        actions.addWidget(self.dismiss)
        actions.addStretch()
        actions.addWidget(self.save)
        layout.addLayout(actions)
        self.delay = QTimer(self, singleShot=True, interval=150)
        self.delay.timeout.connect(self._preview)
        self.listing.currentItemChanged.connect(self._details)
        self.listing.itemChanged.connect(self._checked)
        self.choice.currentIndexChanged.connect(self._choose)
        self.system.currentIndexChanged.connect(self._filter)
        self.search.textChanged.connect(self._filter)
        self.panel.setEnabled(False)
        self._footer()
        submit(partial(art.local_matches, root, games, self.token),
               partial(self._local, game.rom if game else None))

    def tr_art(self, key, **values):
        return TEXT[key][self.code].format(**values)

    def _closed(self):
        self.closed = True
        self.search_cancel.set()
        self.delay.stop()

    def reject(self):
        if self.saving:
            self.cancel.set()
            self.dismiss.setEnabled(False)
            return
        super().reject()

    def _local(self, initial, result, error):
        if self.closed:
            return
        if error:
            self.status.setText(self.t("err_card"))
            return
        self.token, found = result
        self.options = {rom: [src] for rom, src in found.items()}
        self.panel.setEnabled(True)
        self._list(initial)

    def _filter(self):
        self._list(self._rom())

    def _rom(self):
        item = self.listing.currentItem()
        return item.data(Qt.UserRole) if item else None

    def _item_text(self, rom):
        game = self.missing[rom]
        origin = self.options[rom][0].origin if self.options.get(rom) else ""
        tag = self.tr_art(origin) if origin in art.KINDS else origin.upper()
        note = tr(self.lang, "review") if self._uncertain(rom) else ""
        return "  ·  ".join(s for s in (game.system, tag, note, Path(rom).stem) if s)

    def _uncertain(self, rom):
        if not self.options.get(rom):
            return False
        source = self.options[rom][0]
        return source.origin in art.KINDS and (rom, source) not in self.certain

    def _list(self, initial, note=""):
        system = self.system.currentData()
        query = self.search.text().strip().casefold()
        games = [g for g in self.missing.values() if (not system or g.system == system)
                 and (not query or query in g.rom.casefold() or query in g.title.casefold())]
        games.sort(key=lambda g: (not self.options.get(g.rom), g.title.casefold()))
        self.visible = {g.rom for g in games}
        online = any(g.system.upper() in art.REPOS for g in games)
        self.notice.setText(tr(self.lang, "art_notice") if online else self.tr_art("unsupported"))
        self.kind.setEnabled(online)
        self.lookup.setEnabled(online)
        self.checked.intersection_update(self.visible)
        with QSignalBlocker(self.listing):
            self.listing.clear()
            row = 0
            for i, game in enumerate(games):
                rom = game.rom
                item = QListWidgetItem(self._item_text(rom))
                item.setData(Qt.UserRole, rom)
                item.setToolTip(escape(rom))
                if self.options.get(rom) and (
                        not self._uncertain(rom) or self.options[rom][0] in self.hashes):
                    item.setCheckState(Qt.Checked if rom in self.checked else Qt.Unchecked)
                else:
                    item.setFlags(item.flags() & ~Qt.ItemIsUserCheckable)
                if rom == initial:
                    row = i
                self.listing.addItem(item)
            self.listing.setCurrentRow(row)
        self.count.setText(str(len(games)))
        if not games and not note:
            note = self.t("empty") if self.missing else self.tr_art("full")
        self.status.setText(note)
        self.status.setVisible(bool(note))
        self._details()
        self._footer()

    def _details(self):
        rom = self._rom()
        self.delay.stop()
        self.preview_id += 1
        self.retry.hide()
        items = self.options.get(rom, [])
        self.file.setEnabled(bool(rom))
        with QSignalBlocker(self.choice):
            self.choice.clear()
            for source in items:
                tag = (self.tr_art(source.origin) if source.origin in art.KINDS
                       else source.origin.upper())
                self.choice.addItem(f"{tag}   ·   {Path(source.name).name}", source)
                self.choice.setItemData(self.choice.count() - 1, escape(source.name), Qt.ToolTipRole)
            self.choice.setEnabled(len(items) > 1)
        self.choice.setToolTip(escape(items[0].name) if items else "")
        self.image.setToolTip(self.choice.toolTip())
        if not items:
            self.image.setText(self.tr_art("none") if rom else "—")
            return
        self.image.setText(self.tr_art("preview"))
        self.delay.start()

    def _choose(self, pos):
        if pos > 0:
            rom = self._rom()
            items = self.options[rom]
            items.insert(0, items.pop(pos))
            self.checked.discard(rom)
            with QSignalBlocker(self.listing):
                item = self.listing.currentItem()
                item.setText(self._item_text(rom))
                self._enable_choice(item, rom)
            self._details()
            self._footer()

    def _enable_choice(self, item, rom):
        if self._uncertain(rom) and self.options[rom][0] not in self.hashes:
            item.setFlags(item.flags() & ~Qt.ItemIsUserCheckable)
            item.setData(Qt.CheckStateRole, None)
        else:
            item.setFlags(item.flags() | Qt.ItemIsUserCheckable)
            item.setCheckState(Qt.Checked if rom in self.checked else Qt.Unchecked)

    def _preview(self):
        source = self.choice.currentData()
        if source and not self.closed:
            submit(partial(art.load, self.root, self.token, source),
                   partial(self._show_image, self.preview_id, source))

    def _show_image(self, request, source, result, error):
        if self.closed or request != self.preview_id:
            return
        if error:
            key = failure_key(error) if source.origin in art.KINDS else None
            self.image.setText(self.t(key) if key else self.tr_art("failed"))
            self.retry.show()
            return
        self.retry.hide()
        image, self.hashes[source] = result
        with QSignalBlocker(self.listing):
            self._enable_choice(self.listing.currentItem(), self._rom())
        pixmap = QPixmap.fromImage(image)
        self.image.setPixmap(pixmap.scaled(self.image.width() - 12, self.image.height() - 12,
                                           Qt.KeepAspectRatio, Qt.SmoothTransformation))

    def _browse(self):
        path, _ = QFileDialog.getOpenFileName(
            self, self.tr_art("pc"), "", "PNG / JPEG / BMP / WebP (" +
            " ".join("*." + ext for ext in IMAGES) + ")")
        rom = self._rom()
        if path and rom:
            items = self.options.get(rom, [])
            self.options[rom] = [art.Candidate("pc", path)] + [s for s in items if s.origin != "pc"]
            self.checked.add(rom)
            self._list(rom)

    def _online(self):
        self.delay.stop()
        self.preview_id += 1
        games = [self.missing[rom] for rom in sorted(self.visible)]
        self.panel.setEnabled(False)
        self.status.setText(self.tr_art("fetch"))
        self.status.show()
        self._footer()
        submit(partial(art.find_all, self.root, self.token, games,
                       self.kind.currentData(), self.search_cancel),
               self._matched, self._search_progress)

    def _search_progress(self, done, total):
        if not self.closed:
            self.status.setText(f"{self.tr_art('fetch')}   {done + 1} / {total}")

    def _matched(self, result, error):
        if self.closed:
            return
        self.panel.setEnabled(True)
        if error:
            key = "err_card" if isinstance(error, transfer.TransferError) else failure_key(error)
            self.status.setText(self.t(key) if key else self.tr_art("offline"))
            self._footer()
            return
        found, certain, failed = result
        self.certain.update(certain.items())
        for rom, matches in found.items():
            existing = self.options.get(rom, [])
            # A new search must never change previously approved choices.
            keep = [s for s in existing if s not in matches]
            if existing and (rom in self.checked or existing[0].origin == "pc"):
                self.options[rom] = existing + [s for s in matches if s not in existing]
            else:
                self.options[rom] = matches + keep
        note = self.tr_art("matches", n=len(found))
        if failed:
            key = failure_key(next(iter(failed.values())))
            note += "   ·   " + ", ".join(failed) + "   ·   "
            note += self.t(key) if key else self.tr_art("offline")
        self._list(self._rom(), note)

    def _checked(self, item):
        rom = item.data(Qt.UserRole)
        if item.checkState() == Qt.Checked:
            self.checked.add(rom)
        else:
            self.checked.discard(rom)
        self._footer()

    def _select(self, enabled):
        with QSignalBlocker(self.listing):
            for i in range(self.listing.count()):
                item = self.listing.item(i)
                rom = item.data(Qt.UserRole)
                if self.options.get(rom) and item.flags() & Qt.ItemIsUserCheckable:
                    if enabled and self._uncertain(rom):
                        continue
                    item.setCheckState(Qt.Checked if enabled else Qt.Unchecked)
                    if enabled:
                        self.checked.add(rom)
                    else:
                        self.checked.discard(rom)
        self._footer()

    def _footer(self):
        self.clear.setEnabled(bool(self.checked))
        self.save.setText(self.tr_art("save", n=len(self.checked)))
        self.save.setEnabled(bool(self.checked) and self.panel.isEnabled())

    def _save(self):
        if not self.checked or self.saving:
            return
        dialog = dialogs.Panel(self, self.windowTitle())
        dialog.body.addWidget(label(self.tr_art("confirm", n=len(self.checked)), "", True))
        files = QListWidget()
        files.setFixedHeight(min(164, 34 * len(self.checked) + 26))
        for rom in sorted(self.checked):
            source = self.options[rom][0]
            name = f"{rom}   ←   {Path(source.name).name}"
            item = QListWidgetItem(name)
            item.setToolTip(escape(name))
            files.addItem(item)
        dialog.body.addWidget(files)
        dialog.body.addWidget(label(self.t("stay"), "note", True))
        dialog.actions(self.save.text())
        if not dialog.exec():
            return
        self.saving = True
        self.delay.stop()
        self.cancel = Event()
        self.panel.setEnabled(False)
        self.dismiss.setText(self.t("cancel"))
        self.status.show()
        self._footer()
        self._progress(0, len(self.checked))
        choices = {}
        for rom in sorted(self.checked):
            src = self.options[rom][0]
            choices[rom] = src, self.hashes.get(src)
        submit(partial(art.apply, self.root, self.token, choices, self.cancel),
               self._saved, self._progress)

    def _progress(self, done, total):
        if not self.closed and self.saving:
            if done == total:
                self.dismiss.setEnabled(False)
                self.status.setText(self.t("working") + "   ·   " + self.t("stay"))
            else:
                self.status.setText(f"{self.tr_art('busy')}   {done} / {total}")

    def _saved(self, applied, error):
        if self.closed:
            return
        self.saving = False
        self.panel.setEnabled(True)
        self.dismiss.setEnabled(True)
        self.dismiss.setText(self.t("close"))
        self._footer()
        if error:
            code = error.code if isinstance(error, transfer.TransferError) else "io"
            if code == "partial":
                self.changed = True
            self.status.setText(self.t("err_" + code))
            return
        if self.cancel.is_set() and not applied:
            self.status.hide()
            return
        self.changed |= bool(applied)
        self.checked.difference_update(applied)
        for rom in applied:
            del self.missing[rom]
        note = self.tr_art("done", n=len(applied))
        if self.checked:
            note += "   ·   " + self.tr_art("skipped", n=len(self.checked))
        self._list(None, note)
