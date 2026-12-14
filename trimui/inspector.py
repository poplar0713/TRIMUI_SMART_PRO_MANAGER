"""On-demand game identification and BIOS inventory. Every SD operation is read-only."""
from dataclasses import dataclass
from functools import partial
from html import escape
from pathlib import Path
import sqlite3
from threading import Event

from PySide6.QtCore import QSignalBlocker, Qt
from PySide6.QtWidgets import (
    QDialog, QFileDialog, QHBoxLayout, QListWidget, QListWidgetItem,
    QScrollArea, QStackedWidget, QVBoxLayout, QWidget,
)

from . import bios, dialogs, identify, library, pc_library, psp_metadata
from .design import Combo, MINT, button, icon, label
from .i18n import translator
from .inspect_text import HELP, tr
from .jobs import submit
from .network import failure_key


def title(lang):
    return tr(lang, "heading")


def hint(lang):
    return tr(lang, "hint")


@dataclass
class _GameInfo:
    system: str
    firmware: str
    disc: psp_metadata.Metadata | None = None
    status: str = ""
    hashes: tuple | None = None
    match: identify.Match | None = None


def _read_index():
    try:
        return identify.catalogues()
    except (sqlite3.Error, OSError):
        # Embedded information and firmware checks do not depend on the DAT index.
        return None


def _identify(path, system, root, lang, counts, cancel, *, auto=False, checksum=False):
    disc = psp_metadata.read_metadata(path, cancel=cancel) if auto or system == "PSP" else None
    if auto:
        system = "PSP" if disc else pc_library.guess(path, pc_library.FORMATS) or system
    firmware = bios.summary(root, system, lang, path) if root else ""
    result = _GameInfo(system, firmware, disc)
    if counts is None:
        result.status = "invalid"
    elif not counts.get(system):
        result.status = "no_catalogue"
    elif system == "PSP" and path.suffix.lower() in (".iso", ".cso") and not checksum:
        result.status = "pending"
    if result.status and not checksum:
        return result
    result.hashes = identify.fingerprint(path, cancel=cancel)
    if not result.hashes:
        result.status = "unknown"
    elif not result.status:
        try:
            result.match = identify.match_fingerprint(result.hashes, system)
            if not result.match:
                result.status = "nomatch"
            elif result.match.ambiguous:
                result.status = "ambiguous"
        except sqlite3.Error:
            result.status = "invalid"
    return result


def _firmware(root, system, path):
    rows = bios.inspect(root, system, path)
    return rows if rows or library.is_card(root) else None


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
                    min(604, self.screen().availableGeometry().height() - 60))
        outer = QVBoxLayout(self)
        outer.setContentsMargins(24, 18, 24, 18)
        outer.setSpacing(12)
        outer.addWidget(label(self.windowTitle(), "section"))
        self.controls = QWidget()
        ui = QVBoxLayout(self.controls)
        ui.setContentsMargins(0, 0, 0, 0)
        ui.setSpacing(10)
        tabs = QHBoxLayout()
        self.games_tab = button(self.tr_id("game_id"), lambda: self.switch(False), "nav", "games")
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
        self._work(_read_index, partial(self._indexed, auto=not self.preferred))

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
        for code in sorted((set(library._FORMATS) | {self.preferred}) - {""}):
            self.system.addItem(code, code)
        self.system.setCurrentText(self.preferred or "GBA")
        self.system.currentIndexChanged.connect(self._system_changed)
        self.web = button(self.tr_id("online"), lambda: self._catalogue(True), symbol="update")
        self.local = button(self.tr_id("import"), lambda: self._catalogue(False), symbol="folder")
        source.addWidget(self.system, 1)
        source.addWidget(self.web)
        source.addWidget(self.local)
        box.addLayout(source)
        index = QHBoxLayout()
        self.count = label("", "badge", True)
        index.addWidget(self.count, 1)
        credit = label("", "note")
        credit.setTextFormat(Qt.RichText)
        credit.setOpenExternalLinks(True)
        credit.setText('<a style="color:#c3aeff" href="https://github.com/libretro/libretro-database/tree/master/metadat/no-intro">Libretro Database / No-Intro</a> · <a style="color:#c3aeff" href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>')
        index.addWidget(credit)
        box.addLayout(index)
        self.filename = label("", "muted", True)
        self.filename.setTextInteractionFlags(Qt.TextSelectableByMouse)
        box.addWidget(self.filename)
        self.result = label("", "", True)
        self.result.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.result.setStyleSheet("background:#191d2a; border-radius:8px; padding:12px;")
        self.result.setAlignment(Qt.AlignVCenter | Qt.AlignLeading)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.NoFrame)
        scroll.setWidget(self.result)
        box.addWidget(scroll, 1)
        actions = QHBoxLayout()
        self.choose = button(self.tr_id("scan"), self._choose, "primary", "search")
        self.checksum = button(self.tr_id("checksum"), lambda: self._scan(checksum=True))
        actions.addWidget(self.choose)
        actions.addWidget(self.checksum)
        actions.addStretch()
        box.addLayout(actions)
        return page

    def _bios_page(self):
        page = QWidget()
        box = QVBoxLayout(page)
        box.setContentsMargins(0, 2, 0, 2)
        box.addWidget(label(self.tr_id("bios_note"), "muted", True))
        self.bios_target = label("", "badge", True)
        box.addWidget(self.bios_target)
        self.listing = QListWidget()
        self.listing.setTextElideMode(Qt.ElideRight)
        self.listing.currentItemChanged.connect(self._details)
        box.addWidget(self.listing, 1)
        self.details = label("", "", True)
        self.details.setTextInteractionFlags(Qt.TextSelectableByMouse)
        box.addWidget(self.details)
        self.faq = label("", "note")
        self.faq.setTextFormat(Qt.RichText)
        self.faq.setOpenExternalLinks(True)
        self.faq.setText('<a style="color:#c3aeff" href="https://www.ppsspp.org/docs/faq/">PPSSPP · FAQ</a>')
        self.faq.hide()
        box.addWidget(self.faq)
        return page

    def switch(self, show_bios):
        self.games_tab.setChecked(not show_bios)
        self.bios_tab.setChecked(show_bios)
        self.stack.setCurrentIndex(int(show_bios))
        if not show_bios:
            self._selection()
        else:
            code = self.system.currentData() if self.path else ""
            self.bios_target.setText(f"{code}   ·   {self.path.name}" if self.path else "")
            self.bios_target.setVisible(bool(self.path))
            self.listing.clear()
            self.details.clear()
            if self.root:
                self._work(partial(_firmware, self.root, code, self.path), self._bios_results)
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
        counts = self.counts or {}
        self.count.setText(f"{self.tr_id('records')} · {system}   {counts.get(system, 0):,}")
        self.status.setText(self.tr_id("invalid") if self.counts is None else "")
        self.checksum.setVisible(bool(self.path))
        self.filename.setVisible(bool(self.path))
        if not self.path:
            self.result.setTextFormat(Qt.PlainText)
            self.result.setText("   ·   ".join(f"{k}   {n:,}" for k, n in counts.items())
                                or self.tr_id("hint"))

    def _system_changed(self):
        self._selection()
        if self.path:
            self._scan()

    def _indexed(self, counts, *, auto=False):
        self.counts = counts
        self._selection()
        if self.path:
            self._scan(auto=auto)

    def _catalogue(self, online):
        code = self.system.currentData()
        action = self.tr_id("online" if online else "import")
        src = None
        if not online:
            source, _ = QFileDialog.getOpenFileName(self, action, "", "DAT / XML (*.dat *.xml)")
            if not source:
                return
            src = Path(source)
        if self.counts and self.counts.get(code):
            dialog = dialogs.Panel(self, action)
            dialog.body.addWidget(label(code, "section"))
            dialog.body.addWidget(label(self.tr_id("replace"), "", True))
            dialog.actions(action)
            if not dialog.exec():
                return
        self._work(partial(identify.import_dat, code, src, cancel=self.stopped),
                   partial(self._updated, code), "invalid")

    def _updated(self, code, number):
        self._indexed({**(self.counts or {}), code: number})

    def _choose(self):
        path, _ = QFileDialog.getOpenFileName(self, self.tr_id("scan"))
        if path:
            self.path = Path(path)
            self._scan(auto=True)

    def _scan(self, *, auto=False, checksum=False):
        self.filename.setText(self.path.name)
        self.filename.show()
        if not checksum:
            self.result.clear()
        self._work(partial(_identify, self.path, self.system.currentData(), self.root,
                           self.lang, self.counts, self.stopped, auto=auto, checksum=checksum),
                   self._matched)

    def _matched(self, result):
        with QSignalBlocker(self.system):
            self.system.setCurrentText(result.system)
        self._selection()
        # File and DAT strings are untrusted. Only static formatting may become HTML.
        lines = []
        disc = result.disc
        if disc:
            fields = [disc.disc_id, self.tr_id(disc.region) if disc.region else "",
                      f"v{disc.version}" if disc.version else ""]
            if disc.disc_total > 1 and disc.disc_number:
                fields.append(f"UMD {disc.disc_number}/{disc.disc_total}")
            identity = " &nbsp;·&nbsp; ".join(escape(f) for f in fields if f)
            lines.append(f'<span style="font-size:18px;font-weight:700">{escape(disc.title)}</span>'
                         f'<br><span style="color:{MINT}">{identity}</span> &nbsp; '
                         f'<span style="color:#a1aac1">{escape(self.tr_id("embedded"))} (PARAM.SFO)</span>')
        elif result.system == "PSP" and self.path.suffix.lower() in (".iso", ".cso"):
            lines.append(escape(self.tr_id("no_metadata")))
        if result.firmware:
            lines.append(escape(result.firmware))
        match = result.match
        if result.status:
            lines.append("DAT · " + escape(self.tr_id(result.status)))
        elif match:
            note = " · ".join(filter(None, (match.system, match.title, match.region)))
            if not match.strong:
                note += f"   ·   CRC32 · {self.tr_id('review')}"
            lines.append("DAT · " + escape(note))
        if result.hashes:
            _, crc, sha = result.hashes
            lines.append(f'<span dir="ltr">CRC32 &nbsp; {crc.upper()}<br>SHA-1 &nbsp; {sha}</span>')
        self.result.setTextFormat(Qt.RichText)
        self.result.setText("".join(f"<p>{line}</p>" for line in lines))

    def _bios_results(self, rows):
        self.listing.clear()
        if rows is None:
            self.status.setText(self.t("err_card"))
            return
        ordered = sorted(rows, key=lambda row: (row.status == "unmapped", not row.required, row.system))
        for row in ordered:
            text = "   ·   ".join(filter(None, (row.system, row.engine, bios.describe(row, self.lang))))
            symbol, color = ("check", MINT) if row.status in ("ok", "not_needed") else (
                ("alert", "#ffbf84") if row.status == "mismatch" or row.required else ("info", "#a1aac1"))
            item = QListWidgetItem(icon(symbol, color), text)
            item.setData(Qt.UserRole, row)
            item.setToolTip(escape(text))
            self.listing.addItem(item)
        if ordered:
            self.listing.setCurrentRow(0)
        else:
            self.details.setText(self.tr_id("no_checks"))

    def _details(self, item):
        self.faq.hide()
        if not item:
            self.details.clear()
            return
        row = item.data(Qt.UserRole)
        if not row.path:
            self.faq.setVisible(row.status == "not_needed")
            self.details.setText(bios.describe(row, self.lang))
            return
        note = f"{row.path}\nMD5   {row.expected}"
        if row.status == "mismatch":
            note += f"\n{self.tr_id('mismatch')}   {row.actual}"
        self.details.setText(note)
