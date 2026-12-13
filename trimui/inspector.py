"""On-demand game identification and BIOS inventory. Every SD operation is read-only."""
from functools import partial
from html import escape
from pathlib import Path
from threading import Event

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog, QFileDialog, QHBoxLayout, QListWidget, QListWidgetItem,
    QStackedWidget, QVBoxLayout, QWidget,
)

from . import bios, dialogs, identify, library, transfer
from .design import Combo, MINT, button, icon, label
from .i18n import translator
from .inspect_text import HELP, tr
from .jobs import submit
from .network import failure_key


def title(lang):
    return tr(lang, "heading")


def hint(lang):
    return tr(lang, "hint")


def _identify(path, system, cancel):
    match = identify.identify(path, system, cancel=cancel)
    if match:
        return match, (None, match.crc32, match.sha1)
    return None, identify.fingerprint(path, cancel=cancel)


class InspectorDialog(QDialog):
    def __init__(self, root, lang, parent=None, *, system="", path=None):
        super().__init__(parent)
        self.t, self.lang, self.root = translator(lang), lang, root
        self.path = Path(path) if path else None
        self.preferred = system.upper()
        self.stopped = Event()
        self.busy = False
        self.counts = {}
        self.setWindowTitle(title(lang))
        self.setWindowFlag(Qt.WindowContextHelpButtonHint, False)
        self.resize(min(806, self.screen().availableGeometry().width() - 50),
                    min(544, self.screen().availableGeometry().height() - 60))
        outer = QVBoxLayout(self)
        outer.setContentsMargins(24, 18, 24, 18)
        outer.setSpacing(12)
        outer.addWidget(label(self.windowTitle(), "section"))
        self.controls = QWidget()
        ui = QVBoxLayout(self.controls)
        ui.setContentsMargins(0, 0, 0, 0)
        ui.setSpacing(10)
        tabs = QHBoxLayout()
        self.games_tab = button(self.t("games"), lambda: self.switch(False), "nav", "games")
        self.bios_tab = button("BIOS", lambda: self.switch(True), "nav", "emulators")
        for tab in (self.games_tab, self.bios_tab):
            tab.setCheckable(True)
            tab.setAutoDefault(False)
            tabs.addWidget(tab, 1)
        ui.addLayout(tabs)
        self.stack = QStackedWidget()
        self.stack.addWidget(self._rom_page())
        self.stack.addWidget(self._bios_page())
        ui.addWidget(self.stack, 1)
        outer.addWidget(self.controls, 1)
        footer = QHBoxLayout()
        self.status = label("", "muted", True)
        footer.addWidget(self.status, 1)
        self.dismiss = button(self.t("close"), self.reject)
        footer.addWidget(self.dismiss)
        outer.addLayout(footer)
        self.finished.connect(self._closed)
        self.switch(False)
        self._work(identify.catalogues, self._indexed)

    def _closed(self):
        self.stopped.set()

    def tr_id(self, key):
        return tr(self.lang, key)

    def _rom_page(self):
        page = QWidget()
        box = QVBoxLayout(page)
        box.setContentsMargins(0, 2, 0, 2)
        box.setSpacing(10)
        box.addWidget(label(self.tr_id("info"), "muted", True))
        source = QHBoxLayout()
        self.system = Combo()
        for code in sorted(library._FORMATS):
            self.system.addItem(code, code)
        self.system.setCurrentText(self.preferred or "GBA")
        self.system.currentIndexChanged.connect(self._selection)
        self.web = button(self.tr_id("online"), lambda: self._catalogue(True), symbol="update")
        self.local = button(self.tr_id("import"), lambda: self._catalogue(False), symbol="folder")
        source.addWidget(self.system, 1)
        source.addWidget(self.web)
        source.addWidget(self.local)
        box.addLayout(source)
        self.count = label("", "badge", True)
        box.addWidget(self.count)
        credit = label("Libretro Database / No-Intro · CC BY-SA 4.0", "note", True)
        credit.setTextFormat(Qt.RichText)
        credit.setOpenExternalLinks(True)
        credit.setText('<a style="color:#c3aeff" href="https://github.com/libretro/libretro-database/tree/master/metadat/no-intro">Libretro Database / No-Intro</a> · <a style="color:#c3aeff" href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>')
        box.addWidget(credit)
        self.result = label("", "", True)
        self.result.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.result.setStyleSheet("background:#191d2a; border-radius:8px; padding:12px;")
        self.result.setAlignment(Qt.AlignVCenter | Qt.AlignLeading)
        box.addWidget(self.result, 1)
        self.choose = button(self.tr_id("scan"), self._choose, "primary", "search")
        box.addWidget(self.choose, 0, Qt.AlignLeading)
        return page

    def _bios_page(self):
        page = QWidget()
        box = QVBoxLayout(page)
        box.setContentsMargins(0, 2, 0, 2)
        box.addWidget(label(self.tr_id("bios_note"), "muted", True))
        self.listing = QListWidget()
        self.listing.setTextElideMode(Qt.ElideRight)
        self.listing.currentItemChanged.connect(self._details)
        box.addWidget(self.listing, 1)
        self.details = label("", "", True)
        self.details.setTextInteractionFlags(Qt.TextSelectableByMouse)
        box.addWidget(self.details)
        return page

    def switch(self, show_bios):
        self.games_tab.setChecked(not show_bios)
        self.bios_tab.setChecked(show_bios)
        self.stack.setCurrentIndex(int(show_bios))
        if not show_bios:
            self._selection()
        elif self.root:
            self._work(partial(bios.inspect, self.root), self._bios_results)
        else:
            self.status.setText(self.t("need_card"))

    def _work(self, task, callback, fallback="err_io"):
        if self.busy or self.stopped.is_set():
            return
        self.busy = True
        self.controls.setEnabled(False)
        self.dismiss.setText(self.t("cancel"))
        self.status.setText(self.tr_id("reading"))

        def done(value, error):
            if self.stopped.is_set():
                return
            self.busy = False
            self.controls.setEnabled(True)
            self.dismiss.setText(self.t("close"))
            self.status.clear()
            if error:
                net = failure_key(error)
                self.status.setText(self.t(net) if net else (
                    self.tr_id("invalid") if fallback == "invalid" else self.t(fallback)))
            else:
                callback(value)
        submit(task, done)

    def _selection(self):
        system = self.system.currentData()
        self.web.setEnabled(system in identify.ONLINE)
        self.count.setText(f"{self.tr_id('records')} · {system}   {self.counts.get(system, 0):,}")
        self.status.setText(self.tr_id("replace") if self.counts.get(system) else "")
        if not self.path:
            self.result.setText("   ·   ".join(f"{k}   {n:,}" for k, n in self.counts.items())
                                or self.tr_id("hint"))

    def _indexed(self, counts):
        self.counts = counts
        self._selection()
        if self.path:
            self._scan()

    def _catalogue(self, online):
        code = self.system.currentData()
        action = self.tr_id("online" if online else "import")
        src = None
        if not online:
            source, _ = QFileDialog.getOpenFileName(self, action, "", "DAT / XML (*.dat *.xml)")
            if not source:
                return
            src = Path(source)
        if self.counts.get(code):
            dialog = dialogs.Panel(self, action)
            dialog.body.addWidget(label(code, "section"))
            dialog.body.addWidget(label(self.tr_id("replace"), "", True))
            dialog.actions(action)
            if not dialog.exec():
                return
        self._work(partial(identify.import_dat, code, src, cancel=self.stopped),
                   partial(self._updated, code), "invalid")

    def _updated(self, code, number):
        self._indexed({**self.counts, code: number})

    def _choose(self):
        path, _ = QFileDialog.getOpenFileName(self, self.tr_id("scan"))
        if path:
            self.path = Path(path)
            self._scan()

    def _scan(self):
        self.result.setText(self.path.name)
        self._work(partial(_identify, self.path, "", self.stopped), self._matched)

    def _matched(self, result):
        match, info = result
        if not info:
            note = self.tr_id("unknown")
        elif not match:
            note = self.tr_id("nomatch")
        elif match.ambiguous:
            note = self.tr_id("ambiguous")
        else:
            note = " · ".join(filter(None, (match.system, match.title, match.region)))
            if not match.strong:
                note += f"   ·   CRC32 · {self.tr_id('review')}"
        if info:
            _, crc, sha = info
            note += f"\nCRC32   {crc.upper()}\nSHA-1    {sha}"
        self.result.setText(f"{self.path.name}\n{note}")

    def _bios_results(self, rows):
        self.listing.clear()
        ordered = sorted(rows, key=lambda row: (row.system != self.preferred,
                         row.status == "unmapped", not row.required, row.system))
        for row in ordered:
            text = "   ·   ".join(filter(None, (row.system, row.engine, bios.describe(row, self.lang))))
            symbol, color = ("check", MINT) if row.status == "ok" else (
                ("alert", "#ffbf84") if row.status == "mismatch" or row.required else ("info", "#a1aac1"))
            item = QListWidgetItem(icon(symbol, color), text)
            item.setData(Qt.UserRole, row)
            item.setToolTip(escape(text))
            self.listing.addItem(item)
        if ordered:
            self.listing.setCurrentRow(0)
        else:
            self.status.setText(self.t("err_card"))

    def _details(self, item):
        if not item:
            self.details.clear()
            return
        row = item.data(Qt.UserRole)
        if not row.path:
            self.details.setText(self.tr_id("unmapped"))
            return
        note = f"{row.path}\nMD5   {row.expected}"
        if row.status == "mismatch":
            note += f"\n{self.tr_id('mismatch')}   {row.actual}"
        self.details.setText(note)
