"""Preview and explicitly register games missing from a stock handheld list."""
from collections import defaultdict
from functools import partial
from html import escape

from PySide6.QtCore import QSignalBlocker, Qt
from PySide6.QtWidgets import QHBoxLayout, QListWidget, QListWidgetItem

from . import cache_repair
from .cache_text import cache_text
from .design import Combo, button, label
from .dialogs import Panel, message


class RepairPage:
    """One platform per review and per backed-up database replacement."""

    def __init__(self, dialog, layout, focus):
        self.dialog = dialog
        self.tr = partial(cache_text, dialog.manager.lang)
        self.report = None
        self.checked = set()
        self.last_backup = None
        self.focus = focus.rom if focus else None
        self.groups = defaultdict(list)
        for entry in dialog.by_rom.values():
            if entry.game.system != "BEST":
                self.groups[entry.game.system].append(entry.game)
        reports = getattr(dialog.manager, "cache_reports", {})
        self.counts = {code: len(report.missing) for code, report in reports.items()}
        self.system = Combo()
        self.system.setMaxVisibleItems(12)
        self.system.setSizeAdjustPolicy(Combo.AdjustToMinimumContentsLengthWithIcon)
        codes = sorted(self.groups, key=lambda code: (not self.counts.get(code), code))
        for code in codes:
            self.system.addItem(self._caption(code), code)
        if focus and focus.system in codes:
            self.system.setCurrentIndex(codes.index(focus.system))
        self.system.currentIndexChanged.connect(self.load)
        top = QHBoxLayout()
        top.addWidget(self.system, 1)
        self.count = label("", "badge", True)
        top.addWidget(self.count, 2)
        self.reload = button("", self.load, symbol="refresh")
        self.reload.setToolTip(dialog.t("refresh"))
        self.reload.setAccessibleName(self.reload.toolTip())
        top.addWidget(self.reload)
        layout.addLayout(top)
        self.note = label("", "muted", True)
        layout.addWidget(self.note)
        self.listing = QListWidget()
        self.listing.setUniformItemSizes(True)
        self.listing.setSelectionMode(QListWidget.NoSelection)
        self.listing.itemChanged.connect(self._toggle)
        layout.addWidget(self.listing, 1)
        self.manual = label("", "", True)
        self.manual.setStyleSheet("color:#ffcc86")
        layout.addWidget(self.manual)
        bar = QHBoxLayout()
        self.select = button(self.tr("select_all"), lambda: self._mark(True))
        self.clear = button(self.tr("clear"), lambda: self._mark(False))
        self.review = button(self.tr("review"), self._review, "primary")
        self.open_backup = button(dialog.t("open"), self._open_backup, "link", "folder")
        self.open_backup.hide()
        bar.addWidget(self.select)
        bar.addWidget(self.clear)
        bar.addStretch()
        bar.addWidget(self.open_backup)
        bar.addWidget(self.review)
        layout.addLayout(bar)

    def _caption(self, code):
        return f"{code}   ({self.counts[code]})" if self.counts.get(code) else code

    def load(self):
        code = self.system.currentData()
        self.report = None
        self.checked.clear()
        self.listing.clear()
        self.count.clear()
        self.note.clear()
        self.manual.hide()
        self._actions()
        self.reload.setEnabled(bool(code))
        if not code:
            self.note.setText(self.tr("no_cache"))
            return
        self.dialog._job(partial(cache_repair.inspect, self.dialog.root, self.dialog.token,
                                 code, self.groups[code]), self._show)

    def _show(self, report):
        self.report = report
        tr = self.tr
        self.counts[report.system] = len(report.missing)
        self.system.setItemText(self.system.currentIndex(), self._caption(report.system))
        manual = ""
        if report.status != "ok":
            self.note.setText(tr(report.status))
            manual = tr("manual")
        else:
            if report.missing:
                self.count.setText(tr("missing", n=len(report.missing)))
                self.note.setText(tr("note"))
            elif not report.unsupported:
                self.count.setText(self.dialog.t("game_total", n=len(self.groups[report.system])))
                self.note.setText(tr("all_ok"))
            if report.unsupported:
                manual = tr("skipped", n=len(report.unsupported)) + "\n" + tr("manual")
        self.manual.setText(manual)
        self.manual.setVisible(bool(manual))
        with QSignalBlocker(self.listing):
            for game in report.missing:
                item = QListWidgetItem(game.rom)
                item.setData(Qt.UserRole, game.rom)
                item.setFlags(Qt.ItemIsUserCheckable | Qt.ItemIsEnabled)
                checked = game.rom == self.focus or len(report.missing) == 1
                item.setCheckState(Qt.Checked if checked else Qt.Unchecked)
                item.setToolTip(escape(game.rom))
                self.listing.addItem(item)
                if checked:
                    self.checked.add(game.rom)
                    self.listing.scrollToItem(item)
            for game in report.unsupported:
                row = QListWidgetItem(game.rom)
                row.setFlags(Qt.NoItemFlags)
                row.setToolTip(escape(tr("manual")))
                self.listing.addItem(row)
        self.focus = None
        self._actions()

    def _actions(self):
        n = len(self.checked)
        total = len(self.report.missing) if self.report else 0
        self.select.setEnabled(n < total)
        self.clear.setEnabled(bool(n))
        self.review.setEnabled(bool(n))
        self.review.setText(self.tr("review") + (f" ({n})" if n else ""))

    def _toggle(self, item):
        rom = item.data(Qt.UserRole)
        if item.checkState() == Qt.Checked:
            self.checked.add(rom)
        else:
            self.checked.discard(rom)
        self._actions()

    def _mark(self, checked):
        with QSignalBlocker(self.listing):
            for i in range(len(self.report.missing)):
                self.listing.item(i).setCheckState(Qt.Checked if checked else Qt.Unchecked)
        self.checked = {g.rom for g in self.report.missing} if checked else set()
        self._actions()

    def _review(self):
        if not self.report or not self.checked or self.dialog.busy:
            return
        owner, tr = self.dialog, self.tr
        selected = [g.rom for g in self.report.missing if g.rom in self.checked]
        prompt = Panel(owner, tr("title"), 540)
        prompt.resize(650, min(455, owner.screen().availableGeometry().height() - 65))
        heading = self.report.system + "   ·   " + tr("missing", n=len(selected))
        prompt.body.addWidget(label(heading, "section", True))
        preview = QListWidget()
        preview.addItems(selected)
        prompt.body.addWidget(preview, 1)
        prompt.body.addWidget(label(tr("confirm"), "", True))
        prompt.body.addWidget(label(tr("backup") + "   ·   " + str(owner.vault), "muted", True))
        prompt.body.addWidget(label(owner.t("stay"), "badge", True))
        prompt.actions(tr("apply"))
        if prompt.exec():
            owner._job(partial(cache_repair.repair, owner.root, owner.token, owner.vault,
                               self.report, selected), partial(self._saved, len(selected)))

    def _saved(self, count, backup):
        owner = self.dialog
        owner.changed = True
        owner.snapshot = None
        self.last_backup = backup
        self.open_backup.setToolTip(escape(str(backup)))
        self.open_backup.show()
        message(owner, self.tr("done", n=count), self.tr("backup") + "\n" + str(backup))
        self.load()

    def _open_backup(self):
        if self.last_backup:
            self.dialog.manager.open_folder(self.last_backup.parent)
