"""List exchange, collection sharing and a review-first stock cache editor."""
from functools import partial
from pathlib import Path
import sqlite3

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFileDialog, QHBoxLayout, QLineEdit, QListWidget, QListWidgetItem, QStackedWidget,
    QVBoxLayout, QWidget,
)

from . import list_files as files, transfer
from .cache_page import RepairPage
from .cache_text import cache_text
from .dashboard import duration
from .design import Combo, button, label
from .dialogs import Panel, message
from .jobs import submit
from .list_text import HELP, list_text


def _row(layout, *widgets):
    row = QHBoxLayout()
    for widget in widgets:
        row.addWidget(widget, int(isinstance(widget, (Combo, QLineEdit))))
    layout.addLayout(row)


def _combo():
    box = Combo()
    box.setSizeAdjustPolicy(Combo.AdjustToMinimumContentsLengthWithIcon)
    box.setMaxVisibleItems(12)
    return box


class GameLists(Panel):
    def __init__(self, manager, game=None, *, repair=False):
        self.tr_list = partial(list_text, manager.lang)
        tr = self.tr_list
        super().__init__(manager, tr("title"), 685)
        self.setLayoutDirection(Qt.RightToLeft if manager.lang == "ar" else Qt.LeftToRight)
        self.manager = manager
        self.root, self.token, self.vault = manager.root, manager.token, manager.vault
        self.changed = self.busy = False
        self.by_rom = {e.game.rom: e for e in manager.games}
        self.records = {r.game.rom: r for r in manager.history.records} if manager.history else {}
        self.systems = sorted({e.game.system for e in manager.games})
        self.engines = {code: meta.engine for code, meta in manager.browser.metadata.items() if meta.engine}
        self.snapshot = None
        self.edits = {}
        self.focus_rom = game.rom if game else None
        available = manager.screen().availableGeometry()
        self.resize(min(860, available.width()-50), min(650, available.height()-70))
        self.body.setSpacing(10)
        self.body.addWidget(label(tr("title"), "section"))
        self.stack = QStackedWidget()
        self.tabs = []
        nav = QHBoxLayout()
        for i, (name, build) in enumerate(((tr("export"), self._export_page),
                                            (tr("names"), self._names_page),
                                            (self.t("organize"), self._group_page),
                                            (cache_text(manager.lang, "tab"), None))):
            page = QWidget()
            layout = QVBoxLayout(page)
            layout.setContentsMargins(0, 4, 0, 4)
            if build:
                build(layout)
            else:
                self.repair = RepairPage(self, layout, game)
            self.stack.addWidget(page)
            tab = button(name, partial(self._page, i), "nav")
            tab.setCheckable(True)
            self.tabs.append(tab)
            nav.addWidget(tab)
        self.body.addLayout(nav)
        self.body.addWidget(self.stack, 1)
        self.status = label("", "muted", True)
        self.status.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.status.setMaximumHeight(70)
        self.status.setMinimumWidth(1)
        close = button(self.t("close"), self.reject)
        bottom = QHBoxLayout()
        bottom.addWidget(self.status, 1)
        bottom.addWidget(close)
        self.body.addLayout(bottom)
        for b in self.findChildren(type(close)):
            b.setAutoDefault(False)
        if game and game.system in self.editable_systems:
            self.system.setCurrentText(game.system)
        self.system.currentIndexChanged.connect(self._load)
        missing = getattr(manager, "cache_missing", {})
        if repair or (game and game.rom in missing):
            self._page(3)
        else:
            self._page(1 if game and game.system in self.editable_systems else 0)

    def _page(self, index):
        if self.busy:
            return
        for i, tab in enumerate(self.tabs):
            tab.setChecked(index == i)
        self.stack.setCurrentIndex(index)
        self.status.clear()
        if index == 1 and not self.snapshot:
            self._load()
        elif index == 1:
            self._actions()
        elif index == 0:
            self._preview()
        elif index == 3:
            self.repair.load()

    def _job(self, operation, finished, loading=False):
        if self.busy:
            return
        self.busy = True
        self.setEnabled(False)
        self.status.setText(self.t("loading"))

        def done(value, error):
            self.busy = False
            self.setEnabled(True)
            self.status.clear()
            if error:
                if loading and not isinstance(error, transfer.TransferError):
                    self._loaded(None)
                else:
                    self._error(error)
                return
            finished(value)

        submit(operation, done)

    def _error(self, error):
        if isinstance(error, transfer.TransferError):
            text = self.t("err_" + error.code)
            if error.code == "partial":
                text += "\n" + error.detail
        elif isinstance(error, OSError):
            text = self.t("err_io")
        else:
            text = self.tr_list("invalid")
        message(self, self.t("error"), text, True)

    def _write(self, name, produce):
        extension = Path(name).suffix
        path, _ = QFileDialog.getSaveFileName(self, self.tr_list("export"), name,
                                               f"{extension[1:].upper()} (*{extension})")
        if not path:
            return
        if not path.lower().endswith(extension):
            path += extension
        self._job(lambda: files.write_new(self.root, Path(path), produce()),
                  lambda p: self.status.setText(self.tr_list("done") + "  ·  " + p.name))

    def _file_action(self, action, kind):
        title = self.tr_list(action)
        if self.manager.lang in ("ko", "ja", "de"):
            return kind + " " + (title.lower() if self.manager.lang == "de" else title)
        return title + " " + kind

    def _export_page(self, layout):
        self.scope = _combo()
        self.scope.addItem(self.t("all"), None)
        for code in self.systems:
            self.scope.addItem(code, ("system", code))
        for engine in sorted(set(self.engines.values())):
            self.scope.addItem(self.t("by_engine") + "  ·  " + engine, ("engine", engine))
        self.form = _combo()
        self.form.addItems(["CSV", "HTML"])
        self.counter = label("", "badge")
        _row(layout, self.scope, self.form, self.counter)
        self.samples = QListWidget()
        layout.addWidget(self.samples, 1)
        self.columns = [self.t("games"), self.t("system"), self.t("by_engine"),
                        self.t("playtime"), self.t("last")]
        layout.addWidget(label("  ·  ".join(self.columns), "note", True))
        self.send = button(self.tr_list("export"), self._export, "primary")
        layout.addWidget(self.send, 0, Qt.AlignRight)
        self.scope.currentIndexChanged.connect(self._preview)

    def _preview(self):
        self.samples.clear()
        self.rows = []
        scope = self.scope.currentData()
        for rom, e in self.by_rom.items():
            code = e.game.system
            engine = self.engines.get(code, "")
            if scope and scope[1] != (code if scope[0] == "system" else engine):
                continue
            r = self.records.get(rom)
            time = duration(r.seconds) if r and r.seconds is not None else ""
            last = r.last_played.strftime("%Y-%m-%d %H:%M") if r and r.last_played else ""
            self.rows.append([e.title, code, engine, time, last])
        self.counter.setText(self.t("game_total", n=len(self.rows)))
        self.samples.addItems(["   ·   ".join(filter(None, row)) for row in self.rows])
        self.send.setEnabled(bool(self.rows))

    def _export(self):
        is_html = self.form.currentIndex() == 1
        self._write("TRIMUI.html" if is_html else "TRIMUI.csv",
                    partial(files.export_catalog, self.columns, self.rows, is_html, self.manager.lang))

    def _group_page(self, layout):
        self.groups = _combo()
        self.groups.addItems(sorted(self.manager.shelf.groups))
        self.members = QListWidget()
        self.save_group = button(self._file_action("export", "JSON"), self._send_group)
        self.open_group = button(self._file_action("import", "JSON"), self._open_group)
        self.open_group.setEnabled(self.manager.data is not None)
        _row(layout, self.groups, self.save_group, self.open_group)
        layout.addWidget(self.members, 1)
        layout.addWidget(label(self.tr_list("group_hint"), "muted", True))
        self.groups.currentTextChanged.connect(self._members)
        self._members()

    def _members(self):
        self.members.clear()
        names = self.manager.shelf.groups.get(self.groups.currentText(), set())
        self.members.addItems(sorted(f"{self.by_rom[r].game.system}   ·   {self.by_rom[r].title}"
                                     for r in names if r in self.by_rom))
        self.save_group.setEnabled(bool(self.members.count()))

    def _send_group(self):
        name = self.groups.currentText()
        members = set(self.manager.shelf.groups[name]).intersection(self.by_rom)
        self._write("TRIMUI-collection.json", partial(files.export_group, name, members))

    def _open_group(self):
        path, _ = QFileDialog.getOpenFileName(self, self.tr_list("import"), "", "JSON (*.json)")
        if path:
            self._job(partial(files.import_group, Path(path), self.by_rom), self._add_group)

    def _add_group(self, result):
        name, selected, skipped = result
        if not selected:
            message(self, self.t("emu_empty"), self.tr_list("group_hint"))
            return
        panel = Panel(self, self.t("group_new"), 485)
        field = QLineEdit(name[:44])
        field.setMaxLength(44)
        panel.body.addWidget(label(self.t("group_name"), "section"))
        panel.body.addWidget(field)
        panel.body.addWidget(label(f'{self.t("game_total", n=len(selected))}  ·  '
                                   f'{self.tr_list("skipped")}  {skipped}', "muted", True))
        titles = QListWidget()
        titles.addItems(sorted(self.by_rom[r].title for r in selected))
        panel.body.addWidget(titles)
        ok = panel.actions(self.tr_list("new_group"))
        existing = {n.casefold() for n in self.manager.shelf.groups}
        valid = lambda s: ok.setEnabled(bool(s.strip()) and s.strip().casefold() not in existing)
        field.textChanged.connect(valid)
        if field.text().casefold() in existing:
            field.setText(field.text()[:40] + " (2)")
        valid(field.text())
        if panel.exec():
            name = field.text().strip()
            try:
                transfer._check(self.root, self.token)
                files.save_group(self.manager.data, name, selected)
            except (transfer.TransferError, ValueError, OSError, sqlite3.Error) as exc:
                self._error(exc)
                return
            self.manager.shelf.groups[name] = selected
            self.groups.addItem(name)
            self.groups.setCurrentText(name)
            self.changed = True
            self.status.setText(self.tr_list("done"))

    def _names_page(self, layout):
        tr = self.tr_list
        self.system = _combo()
        self.editable_systems = [s for s in self.systems if s != "BEST"]
        self.system.addItems(self.editable_systems)
        self.search = QLineEdit()
        self.search.setPlaceholderText(self.t("search"))
        self.search.setClearButtonEnabled(True)
        _row(layout, self.system, self.search)
        self.listing = QListWidget()
        self.listing.setUniformItemSizes(True)
        layout.addWidget(self.listing, 1)
        self.file = label("", "note")
        self.file.setMinimumWidth(1)
        layout.addWidget(self.file)
        self.field = QLineEdit()
        self.field.setMaxLength(120)
        self.field.setPlaceholderText(tr("names"))
        self.clear = button(tr("reset_name"), self._reset)
        _row(layout, self.field, self.clear)
        self.load_xml = button(self._file_action("import", "XML"), self._import_xml)
        self.save_xml = button(self._file_action("export", "XML"), self._export_xml)
        self.trim = button(tr("cleanup"), self._clean)
        _row(layout, self.trim, self.load_xml, self.save_xml)
        self.previous = button(tr("undo"), self._previous, "link")
        self.review = button(tr("review"), self._review, "primary")
        self.discard = button(tr("discard"), self._discard)
        _row(layout, self.previous, self.discard, self.review)
        self.listing.currentItemChanged.connect(self._focus)
        self.field.textEdited.connect(self._edit)
        self.search.textChanged.connect(self._filter)
        self._actions()

    def _load(self):
        self.snapshot = None
        self.edits.clear()
        self.listing.clear()
        self.search.clear()
        self._actions()
        code = self.system.currentText()
        if not code:
            self._loaded(None)
            return
        roms = [r for r, e in self.by_rom.items() if e.game.system == code]
        self._job(partial(files.read_names, self.root, self.token, code, roms),
                  self._loaded, loading=True)

    def _loaded(self, result):
        self.snapshot = result
        self._fill(self.focus_rom)
        self.focus_rom = None

    def _fill(self, focus=None):
        self.listing.clear()
        if self.snapshot:
            for rom, name in self.snapshot.names.items():
                item = QListWidgetItem(self._caption(rom, name))
                item.setData(Qt.UserRole, rom)
                self.listing.addItem(item)
                if rom == focus:
                    self.listing.setCurrentItem(item)
        self._filter()
        self._actions()

    def _caption(self, rom, name):
        return f"●   {name}    →    {self.edits[rom]}" if rom in self.edits else name

    def _filter(self):
        search = self.search.text().strip().casefold()
        first = None
        for i in range(self.listing.count()):
            row = self.listing.item(i)
            hidden = bool(search) and search not in (row.text() + row.data(Qt.UserRole)).casefold()
            row.setHidden(hidden)
            if not hidden and first is None:
                first = row
        current = self.listing.currentItem()
        if current is None or current.isHidden():
            self.listing.setCurrentItem(first)
        self._focus()

    def _rom(self):
        item = self.listing.currentItem()
        return item.data(Qt.UserRole) if item and not item.isHidden() else None

    def _focus(self):
        rom = self._rom()
        self.field.setEnabled(bool(rom))
        self.clear.setEnabled(bool(rom))
        self.file.setText(self.file.fontMetrics().elidedText(rom or "", Qt.ElideMiddle, self.width()-80))
        self.field.setText(self.edits.get(rom, self.snapshot.names[rom]) if rom else "")

    def _edit(self, name):
        rom = self._rom()
        if rom:
            old = self.snapshot.names[rom]
            if name.strip() == old:
                self.edits.pop(rom, None)
            else:
                self.edits[rom] = name.strip()
            self.listing.currentItem().setText(self._caption(rom, old))
            self._actions()

    def _reset(self):
        name = self.snapshot.names[self._rom()]
        self.field.setText(name)
        self._edit(name)

    def _discard(self):
        self.edits.clear()
        self._fill(self._rom())

    def _actions(self):
        enabled = bool(self.snapshot and self.snapshot.names)
        for w in self.load_xml, self.trim, self.search:
            w.setEnabled(enabled)
        self.system.setEnabled(not self.edits)
        self.previous.setEnabled(enabled and not self.edits)
        self.save_xml.setEnabled(bool(self.system.currentText()))
        self.discard.setEnabled(bool(self.edits))
        self.review.setEnabled(bool(self.edits) and all(self.edits.values()))
        self.review.setText(self.tr_list("review") + (f" ({len(self.edits)})" if self.edits else ""))
        if hasattr(self, "status"):
            self.tabs[3].setEnabled(not self.edits)
            self.tabs[3].setToolTip(self.tr_list("unsaved") if self.edits else "")
            self.status.setText(self.tr_list("unsaved") if self.edits else
                                self.t("game_total", n=len(self.snapshot.names)) if enabled else
                                self.tr_list("unavailable"))

    def _clean(self):
        for i in range(self.listing.count()):
            row = self.listing.item(i)
            key = row.data(Qt.UserRole)
            if not row.isHidden() and key not in self.edits:
                name = self.snapshot.names[key]
                updated = files.clean_title(name)
                if updated != name:
                    self.edits[key] = updated
        self._fill(self._rom())

    def _previous(self):
        self._job(partial(files.previous_names, self.root, self.token, self.vault, self.snapshot),
                  self._undo)

    def _undo(self, changes):
        self.edits = changes
        self._fill(self._rom())
        if not changes:
            self.status.setText(self.tr_list("not_found"))

    def _export_xml(self):
        code = self.system.currentText()
        names = {r: e.title for r, e in self.by_rom.items() if e.game.system == code}
        if self.snapshot:
            names.update(self.snapshot.names)
        names.update(self.edits)
        self._write("gamelist.xml", partial(files.export_xml, names, code))

    def _import_xml(self):
        path, _ = QFileDialog.getOpenFileName(self, self.tr_list("import"), "", "XML (*.xml)")
        if path:
            self._job(partial(files.import_xml, Path(path), self.snapshot.system, self.snapshot.names),
                      self._imported)

    def _imported(self, result):
        names, skipped = result
        for key, value in names.items():
            if key in self.edits:
                skipped += 1
            elif value != self.snapshot.names[key]:
                self.edits[key] = value
        self._fill(self._rom())
        self.status.setText(self.status.text() + f'   ·   {self.tr_list("skipped")}  {skipped}')

    def _review(self):
        dialog = Panel(self, self.tr_list("review"), 570)
        dialog.resize(700, min(560, self.screen().availableGeometry().height()-80))
        dialog.body.addWidget(label(self.t("game_total", n=len(self.edits)), "section"))
        preview = QListWidget()
        for rom, name in self.edits.items():
            preview.addItem(f"{self.snapshot.names[rom]}    →    {name}\n{rom}")
        dialog.body.addWidget(preview, 1)
        dialog.body.addWidget(label(HELP[self.manager.lang], "muted", True))
        dialog.actions(self.tr_list("apply"))
        if dialog.exec():
            self.focus_rom = self._rom()
            self._job(partial(files.update_names, self.root, self.token, self.vault,
                              self.snapshot, self.edits.copy()), self._saved)

    def _saved(self, backup):
        self.changed = True
        self.edits.clear()
        message(self, self.tr_list("done"), self.t("backups") + "\n" + str(backup.parent))
        self._load()

    def reject(self):
        if self.busy:
            return
        if self.edits:
            prompt = Panel(self, self.tr_list("names"), 460)
            prompt.body.addWidget(label(self.tr_list("unsaved"), "", True))
            prompt.actions(self.tr_list("discard"), "danger")
            if not prompt.exec():
                return
        super().reject()
