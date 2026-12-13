"""Storage manager for the connected SD card."""
from __future__ import annotations

from functools import partial
from pathlib import Path
import shutil
from threading import Event
from time import monotonic

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QButtonGroup, QCheckBox, QDialog, QFileDialog, QHBoxLayout, QHeaderView, QLineEdit, QSpinBox,
    QListWidget, QProgressBar, QStackedWidget, QTreeWidget,
    QTreeWidgetItem, QVBoxLayout, QWidget,
)

from . import storage_ops as ops
from . import transfer
from .design import Combo, MINT, button, icon, label, pretty_size
from .dialogs import Panel, message
from .i18n import LANGUAGES, TEXT as COMMON
from .jobs import submit
from .storage_text import TEXT


class StorageDialog(QDialog):
    """Capture one device identity and hold it through every operation."""

    def __init__(self, root, games, lang, parent=None, *, needed=0, favorites=(), protected=()):
        super().__init__(parent)
        self.root, self.games = root, tuple(games)
        self.token = getattr(parent, "token", None) or transfer.card_token(root)
        self.vault = getattr(parent, "vault", Path.home() / "TRIMUI Backups")
        self.needed = max(0, needed)
        self.favorites, self.protected = tuple(favorites), tuple(protected)
        self.column = list(LANGUAGES).index(lang)
        from .library_text import language
        self.lt = language(lang)
        self.finished_games = {rom for rom, note in getattr(getattr(parent, "shelf", None), "notes", {}).items()
                               if note.completed}
        self.changed = False
        self.running = None
        self.selected = {}
        self.rows = []
        self.chosen = 0
        self.setWindowTitle(self.t("storage"))
        self.setWindowFlag(Qt.WindowContextHelpButtonHint, False)
        self.resize(840, min(615, self.screen().availableGeometry().height() - 55))
        outer = QVBoxLayout(self)
        outer.setContentsMargins(22, 20, 22, 18)
        outer.setSpacing(12)
        self.content = QWidget()
        panel = QVBoxLayout(self.content)
        panel.setContentsMargins(0, 0, 0, 0)
        panel.setSpacing(14)
        tabs = QHBoxLayout()
        self.group = QButtonGroup(self)
        self.pages = QStackedWidget()
        for index, (title, symbol, build) in enumerate((
            ("cleanup", "drive", self._cleanup_page),
            ("diagnose", "search", self._check_page),
            ("migrate", "card", self._copy_page),
        )):
            tab = button(self.t(title), symbol=symbol)
            tab.setCheckable(True)
            tab.setAutoDefault(False)
            tab.setStyleSheet("QPushButton:checked {background:#352e50;color:#d3c2ff;border-color:#9477cf;}")
            self.group.addButton(tab, index)
            tab.setChecked(index == 0)
            tabs.addWidget(tab, 1)
            page = QWidget()
            area = QVBoxLayout(page)
            area.setContentsMargins(0, 0, 0, 0)
            area.setSpacing(12)
            build(area)
            self.pages.addWidget(page)
        self.group.idClicked.connect(self.pages.setCurrentIndex)
        panel.addLayout(tabs)
        panel.addWidget(self.pages, 1)
        outer.addWidget(self.content, 1)
        footer = QHBoxLayout()
        self.status = label("", "note", True)
        self.progress = QProgressBar()
        self.progress.setFixedWidth(150)
        self.progress.setTextVisible(False)
        self.close_button = button(self.t("close"), self.reject)
        self.close_button.setAutoDefault(False)
        footer.addWidget(self.status, 1)
        footer.addWidget(self.progress)
        footer.addWidget(self.close_button)
        outer.addLayout(footer)
        activity = getattr(getattr(parent, "dashboard", None), "activity", None)
        records = getattr(activity, "records", ())

        def load(cancel, progress):
            rows = ops.candidates(root, self.games, self.token, self.favorites,
                                  self.protected, records, cancel)
            return rows, shutil.disk_usage(root).free

        self._run(load, self._loaded, "scanning")

    def t(self, key, **kwargs):
        strings = TEXT if key in TEXT else COMMON
        return strings[key][self.column].format(**kwargs)

    def _cleanup_page(self, area):
        area.addWidget(label(self.t("cleanup_tip"), "muted", True))
        search_row = QHBoxLayout()
        self.search = QLineEdit(placeholderText=self.t("search"))
        self.search.setClearButtonEnabled(True)
        self.search.textChanged.connect(self._filter)
        search_row.addWidget(self.search, 1)
        self.sort = Combo()
        self.sort.addItems([self.t("oldest"), self.t("size"), self.t("title")])
        self.sort.currentIndexChanged.connect(self._fill)
        search_row.addWidget(self.sort)
        area.addLayout(search_row)
        suggestions = QHBoxLayout()
        self.goal = QSpinBox()
        self.goal.setRange(1, 4_194_304)
        self.goal.setSuffix(" MiB")
        self.goal.setValue((self.needed + 1048575) // 1048576 if self.needed else 1024)
        self.goal.setReadOnly(bool(self.needed))
        self.prefer = QCheckBox(self.lt("finished_first"))
        self.include_undated = QCheckBox("+ " + self.t("undated"))
        suggestions.addWidget(self.goal)
        suggestions.addWidget(self.prefer)
        suggestions.addWidget(self.include_undated)
        suggestions.addStretch()
        recommend = button(self.lt("suggest"), self._recommend, symbol="star")
        recommend.setToolTip(self.lt("older"))
        suggestions.addWidget(recommend)
        area.addLayout(suggestions)
        self.tree = QTreeWidget()
        self.tree.setRootIsDecorated(False)
        self.tree.setUniformRowHeights(True)
        self.tree.setStyleSheet("""
            QTreeWidget {border:1px solid #30354b;background:#191d2a;border-radius:7px;outline:0;}
            QTreeWidget::item {padding:5px 3px;border-bottom:1px solid #23273a;}
            QTreeWidget::item:selected {background:#423960;}
            QHeaderView::section {background:#24283b;color:#c7b5f5;border:0;padding:7px;}
        """)
        self.tree.setHeaderLabels([self.t(k) for k in ("rom", "system", "last", "reclaim")])
        header = self.tree.header()
        header.setStretchLastSection(False)
        header.setSectionResizeMode(0, QHeaderView.Stretch)
        for section in range(1, 4):
            header.setSectionResizeMode(section, QHeaderView.ResizeToContents)
        self.tree.itemChanged.connect(self._choose)
        area.addWidget(self.tree, 1)
        line = QHBoxLayout()
        self.summary = label("", "badge", True)
        self.clear = button(self.t("reset_pick"), self._clear, "link")
        self.review = button(self.t("review"), self._review, "primary")
        self.review.setAutoDefault(False)
        line.addWidget(self.summary, 1)
        line.addWidget(self.clear)
        line.addSpacing(10)
        line.addWidget(self.review)
        area.addLayout(line)
        self._summarize()

    def _loaded(self, data):
        self.rows, free = data
        self._fill()
        count = len(self.rows)
        items = self.t("one_game" if count == 1 else "game_total", n=count)
        self.status.setText(self.t("free", n=pretty_size(free)) + "   ·   " +
                            (items if count else self.t("no_candidates")))

    def _fill(self):
        self.tree.blockSignals(True)
        self.tree.clear()
        rows = self.rows
        if self.sort.currentIndex() == 1:
            rows = sorted(rows, key=lambda r: -r.reclaim)
        elif self.sort.currentIndex() == 2:
            rows = sorted(rows, key=lambda r: r.game.title.casefold())
        for row in rows:
            game = row.game
            when = (row.played.date().isoformat() if row.played else
                    self.t("recent" if row.recent else "undated"))
            item = QTreeWidgetItem([Path(game.rom).name, game.system, when, pretty_size(row.reclaim)])
            item.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable | Qt.ItemIsUserCheckable)
            item.setCheckState(0, Qt.Checked if game.rom in self.selected else Qt.Unchecked)
            item.setData(0, Qt.UserRole, row)
            item.setToolTip(0, game.rom)
            item.setTextAlignment(3, Qt.AlignRight | Qt.AlignVCenter)
            self.tree.addTopLevelItem(item)
        self.tree.blockSignals(False)
        if self.search.text():
            self._filter(self.search.text())

    def _filter(self, text):
        text = text.strip().casefold()
        for i in range(self.tree.topLevelItemCount()):
            item = self.tree.topLevelItem(i)
            game = item.data(0, Qt.UserRole).game
            item.setHidden(text not in (game.rom + " " + game.title).casefold())

    def _choose(self, item, column):
        if column != 0:
            return
        row = item.data(0, Qt.UserRole)
        if item.checkState(0) == Qt.Checked:
            self.selected[row.game.rom] = row
        else:
            self.selected.pop(row.game.rom, None)
        self._summarize()

    def _clear(self):
        self.selected.clear()
        self._fill()
        self._summarize()

    def _recommend(self):
        self.search.clear()
        chosen = ops.recommend(self.rows, self.needed or self.goal.value() * 1048576,
                               self.finished_games if self.prefer.isChecked() else (),
                               undated=self.include_undated.isChecked())
        self.selected = {r.game.rom: r for r in chosen}
        self._fill()
        self._summarize()
        hint = self.lt("older") if not self.include_undated.isChecked() else self.t("cleanup_tip")
        self.status.setText(hint if chosen else self.t("no_candidates") + "  " + hint)
        if chosen:
            for i in range(self.tree.topLevelItemCount()):
                item = self.tree.topLevelItem(i)
                if item.checkState(0) == Qt.Checked:
                    self.tree.scrollToItem(item)
                    break

    def _summarize(self):
        self.chosen = sum(row.reclaim for row in self.selected.values())
        summary = self.t("picked", n=len(self.selected), size=pretty_size(self.chosen))
        if self.needed > self.chosen:
            summary += "   ·   " + self.t("need", size=pretty_size(self.needed - self.chosen))
        self.summary.setText(summary)
        self.clear.setEnabled(bool(self.selected))
        self.review.setEnabled(bool(self.selected) and self.chosen >= self.needed)

    def _review(self):
        games = [row.game for row in self.selected.values()]
        if not games or self.chosen < self.needed:
            return
        panel = Panel(self, self.t("review"), 565)
        panel.resize(650, min(530, self.height()))
        panel.body.addWidget(label(self.summary.text(), "section", True))
        panel.body.addWidget(label(self.t("archive_text"), "muted", True))
        listing = QListWidget()
        for game in games:
            for path in game.files:
                prefix = f"[{self.t('shared')}]  " if path in game.shared else ""
                listing.addItem(prefix + path)
        panel.body.addWidget(listing, 1)
        panel.body.addWidget(label(self.t("save_hint"), "note", True))
        panel.body.addWidget(label(f"→  {self.vault}   ·   {pretty_size(sum(g.size for g in games))}", "badge", True))
        panel.actions(self.t("archive"), "danger")
        if not panel.exec():
            return
        archive = partial(ops.archive_batch, self.root, self.vault, games, self.token,
                          self.favorites, self.protected)
        self._run(archive, self._archived, "working")

    def _archived(self, copies):
        self.changed = True
        try:
            transfer._check(self.root, self.token)
            size = pretty_size(shutil.disk_usage(self.root).free)
        except (OSError, transfer.TransferError):
            size = "—"
        items = self.t("one_game" if len(copies) == 1 else "game_total", n=len(copies))
        info = self.t("archived", items=items, size=size)
        message(self, self.t("success"), f"{info}\n\n{self.vault}\n\n" + self.t("updated"))
        self.accept()

    def _check_page(self, area):
        area.addWidget(label(self.t("diagnose_tip"), "muted", True))
        top = QHBoxLayout()
        self.category = Combo()
        self.category.currentIndexChanged.connect(self._show_category)
        self.category.setVisible(False)
        top.addWidget(self.category, 1)
        top.addWidget(button(self.t("scan_now"), self._scan, "primary", "search"), 0, Qt.AlignRight)
        area.addLayout(top)
        self.findings = QListWidget()
        self.findings.setSelectionMode(QListWidget.ExtendedSelection)
        self.findings.setWordWrap(True)
        area.addWidget(self.findings, 1)
        self.context = label(self.t("check_note"), "note", True)
        area.addWidget(self.context)

    def _scan(self):
        self._run(partial(ops.diagnose, self.root, self.games, self.token),
                  self._scanned, "check_wait")

    def _scanned(self, result):
        self.category.clear()
        self.findings.clear()
        self.categories = {}
        if result.duplicates:
            self.categories["duplicates"] = [
                f"#{i}    {path}" for i, group in enumerate(result.duplicates, 1)
                for path in group
            ]
        warnings = []
        for key, paths in result.findings.items():
            if key in ("missing_art", "seven", "unlinked", "disc"):
                self.categories[key] = paths
            else:
                warnings.extend(f"{path}\n{self.t(key)}" for path in paths)
        if warnings:
            self.categories["file_checks"] = warnings
        for key, values in self.categories.items():
            n = len(result.duplicates) if key == "duplicates" else len(values)
            self.category.addItem(f"{self.t(key)}   ·   {n}", key)
        self.category.setVisible(bool(self.categories))
        if not self.categories:
            self.findings.addItem(self.t("clean"))
            self.context.setText(self.t("check_note"))

    def _show_category(self):
        key = self.category.currentData()
        if key:
            self.findings.clear()
            self.findings.addItems(self.categories[key])
            self.context.setText(self.t(key + "_tip" if key + "_tip" in TEXT else "check_note"))

    def _copy_page(self, area):
        area.addStretch()
        sign = label()
        sign.setPixmap(icon("card", MINT).pixmap(36))
        area.addWidget(sign)
        area.addWidget(label(self.t("migrate"), "section"))
        area.addWidget(label(self.t("copy_tip"), "", True))
        area.addWidget(label(self.t("copy_note"), "muted", True))
        source = label(str(self.root), "badge", True)
        source.setTextInteractionFlags(Qt.TextSelectableByMouse)
        area.addWidget(source)
        area.addWidget(button(self.t("target"), self._copy, "primary", "folder"), 0, Qt.AlignLeft)
        area.addStretch(2)

    def _copy(self):
        folder = QFileDialog.getExistingDirectory(self, self.t("target"), str(Path.home()))
        if not folder:
            return
        dest = Path(folder)
        confirm = Panel(self, self.t("migrate"), 510)
        confirm.body.addWidget(label(self.t("copy_tip"), "", True))
        confirm.body.addWidget(label(f"{self.root}\n→  {dest}", "badge", True))
        confirm.body.addWidget(label(self.t("stay"), "muted", True))
        confirm.actions(self.t("copy_now"))
        if confirm.exec():
            self._run(partial(ops.migrate, self.root, dest, self.token),
                      partial(self._copied, dest), "working")

    def _copied(self, dest, count):
        message(self, self.t("success"), self.t("files", n=count) + f"\nSHA-256  ✓\n\n{dest}")

    def _run(self, action, done, title):
        self.content.setEnabled(False)
        self.phase = self.t(title)
        self.status.setText(self.phase)
        self.close_button.setText(self.t("cancel"))
        self.progress.setRange(0, 0)
        self.progress.show()
        cancel = self.running = Event()

        def work(publish):
            last = 0

            def report(value, total):
                nonlocal last
                now = monotonic()
                if not total or now - last > 0.08:
                    publish(value, total)
                    last = now

            return action(cancel, report)

        submit(work, partial(self._finished, done), self._report)

    def _report(self, value, total):
        if total:
            self.progress.setRange(0, 1000)
            self.progress.setValue(int(value * 1000 / total))
            if self.close_button.isEnabled():
                self.status.setText(f"{self.phase}   ·   {min(99, value * 100 // total)}%")
        else:
            self.progress.setRange(0, 0)
            self.status.setText(self.t("finishing"))
            self.close_button.setEnabled(False)

    def _finished(self, done, result, error):
        self.running = None
        self.progress.hide()
        self.status.clear()
        self.content.setEnabled(True)
        self.close_button.setEnabled(True)
        self.close_button.setText(self.t("close"))
        if isinstance(error, ops.Cancelled):
            if done == self._loaded:
                self.reject()
            else:
                self.status.setText(self.t("stopped"))
        elif error:
            key = "err_" + getattr(error, "code", "io")
            if key not in COMMON and key not in TEXT:
                key = "err_io"
            info = self.t(key) + "\n\n" + str(getattr(error, "detail", error))
            message(self, self.t("error"), info, True)
            if key == "err_partial":
                self.changed = True
            if key in ("err_card", "err_partial", "err_changed"):
                self.reject()
        else:
            done(result)

    def reject(self):
        if self.running is not None:
            if self.close_button.isEnabled():
                self.running.set()
                self.close_button.setEnabled(False)
                self.status.setText(self.t("finishing"))
            return
        super().reject()

    def closeEvent(self, event):
        if self.running is not None:
            event.ignore()
            self.reject()
        else:
            super().closeEvent(event)
