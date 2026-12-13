"""PC-only editing of collections, game notes and display names."""
from dataclasses import replace
import sqlite3

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QCheckBox, QHBoxLayout, QLineEdit, QListWidget,
                               QListWidgetItem, QPlainTextEdit)

from .design import Combo, button, label
from .dialogs import Panel, message
from .personal import Note


def item_for(box, name, checked, key=None):
    row = QListWidgetItem(name)
    row.setData(Qt.UserRole, key or name)
    row.setCheckState(Qt.Checked if checked else Qt.Unchecked)
    box.addItem(row)
    return row


def selection(box):
    return {box.item(i).data(Qt.UserRole) for i in range(box.count())
            if box.item(i).checkState() == Qt.Checked}


def apply_note(entry, shelf):
    rom = entry.library_key
    note = shelf.notes.get(rom)
    return replace(entry, alias=note.alias if note else "", starred=shelf.starred(rom))


class Editor(Panel):
    def __init__(self, manager, entry, *, pc=False):
        t = manager.t
        super().__init__(manager, t("notebook"), 490)
        self.setFixedWidth(510)
        self.body.setSpacing(9)
        self.manager = manager
        self.rom = entry.library_key
        self.data = manager.pc_data if pc else manager.data
        self.shelf = manager.pc_shelf if pc else manager.shelf
        note = self.shelf.notes.get(self.rom, Note())
        self.body.addWidget(label(t("alias"), "section"))
        self.alias = QLineEdit(note.alias)
        self.alias.setMaxLength(120)
        self.alias.setPlaceholderText(entry.game.title)
        self.body.addWidget(self.alias)
        self.star = QCheckBox("★ " + t("favorites") + " · PC")
        self.star.setChecked(note.starred)
        self.finished_box = QCheckBox(t("finished_game"))
        self.finished_box.setChecked(note.completed)
        self.rating = Combo()
        self.rating.addItems([t("rating")] + ["★"*n for n in range(1, 6)])
        self.rating.setCurrentIndex(note.rating)
        row = QHBoxLayout()
        for w in (self.star, self.finished_box, self.rating):
            row.addWidget(w)
        self.body.addLayout(row)
        self.body.addWidget(label(t("notebook")))
        self.memo = QPlainTextEdit()
        self.memo.setFixedHeight(88)
        self.memo.setStyleSheet("background:#1c2030;border:1px solid #353b51;border-radius:7px;padding:6px")
        self.memo.setPlaceholderText(t("memo"))
        self.memo.setPlainText(note.memo)
        self.body.addWidget(self.memo)
        self.groups = QListWidget()
        if self.shelf.groups:
            self.body.addWidget(label(t("organize")))
            self.groups.setFixedHeight(86)
            for name, members in self.shelf.groups.items():
                item_for(self.groups, name, self.rom in members)
            self.body.addWidget(self.groups)
        self.body.addWidget(label(t("pc_only"), "note", True))
        self.actions(t("apply_pc"))

    def accept(self):
        note = Note(self.alias.text().strip(), self.memo.toPlainText().strip(),
                    self.rating.currentIndex(), self.finished_box.isChecked(), self.star.isChecked())
        names = selection(self.groups)
        try:
            self.data.edit(self.rom, note, names)
        except (sqlite3.Error, OSError):
            message(self, self.t("error"), self.t("pc_failed"), True)
            return
        self.shelf.notes[self.rom] = note
        for name, members in self.shelf.groups.items():
            (members.add if name in names else members.discard)(self.rom)
        super().accept()


class Collections(Panel):
    def __init__(self, manager, *, pc=False):
        t = manager.t
        super().__init__(manager, t("organize"), 650)
        self.resize(710, min(660, manager.screen().availableGeometry().height()-80))
        self.manager = manager
        self.groups = (manager.pc_shelf if pc else manager.shelf).groups
        self.entries = manager.copies if pc else manager.games
        self.data = manager.pc_data if pc else manager.data
        self.body.addWidget(label(t("organize"), "section"))
        self.body.addWidget(label(t("pc_only"), "note", True))
        self.box = Combo()
        self.box.setSizeAdjustPolicy(Combo.AdjustToMinimumContentsLengthWithIcon)
        self.new = button(t("group_new"), lambda: self.change("new"), symbol="plus")
        self.rename = button(t("group_rename"), lambda: self.change("rename"))
        self.remove = button(t("group_remove"), lambda: self.change("remove"))
        row = QHBoxLayout()
        row.addWidget(self.box, 1)
        for w in self.new, self.rename, self.remove:
            row.addWidget(w)
        self.body.addLayout(row)
        row = QHBoxLayout()
        self.search = QLineEdit()
        self.search.setPlaceholderText(t("search"))
        self.search.setClearButtonEnabled(True)
        self.only = QCheckBox(t("group_only"))
        self.count = label("", "number")
        row.addWidget(self.search, 1)
        row.addWidget(self.only)
        row.addWidget(self.count)
        self.body.addLayout(row)
        self.items = QListWidget()
        self.items.setUniformItemSizes(True)
        self.body.addWidget(self.items, 1)
        self.save = self.actions(t("apply_pc"))
        self.pending = {name: members.copy() for name, members in self.groups.items()}
        self.search.textChanged.connect(self.filter)
        self.only.toggled.connect(self.filter)
        self.box.currentTextChanged.connect(self.populate)
        self.items.itemChanged.connect(self.checked)
        self.fill()

    def fill(self, current=""):
        self.box.blockSignals(True)
        self.box.clear()
        self.box.addItems(sorted(self.groups, key=str.casefold))
        if current:
            self.box.setCurrentText(current)
        self.box.blockSignals(False)
        self.populate()

    def populate(self):
        group = self.box.currentText()
        enabled = group in self.groups
        for w in (self.box, self.search, self.only, self.items, self.rename, self.remove, self.save):
            w.setEnabled(enabled)
        self.items.blockSignals(True)
        self.items.clear()
        if enabled:
            selected = self.pending[group]
            for entry in self.entries:
                rom = entry.library_key
                row = item_for(self.items, f"{entry.game.system}    ·    {entry.title}", rom in selected, rom)
                row.setToolTip(rom)
            self.count.setText(str(len(selected)))
        else:
            self.count.setText("0")
        self.items.blockSignals(False)
        self.filter()

    def checked(self, row):
        members = self.pending[self.box.currentText()]
        checked = row.checkState() == Qt.Checked
        (members.add if checked else members.discard)(row.data(Qt.UserRole))
        self.count.setText(str(len(members)))
        if self.only.isChecked() and not checked:
            row.setHidden(True)

    def filter(self):
        term = self.search.text().strip().casefold()
        only = self.only.isChecked()
        for i in range(self.items.count()):
            row = self.items.item(i)
            row.setHidden((only and row.checkState() != Qt.Checked) or
                          (bool(term) and term not in (row.text()+" "+row.data(Qt.UserRole)).casefold()))

    def change(self, action):
        old = self.box.currentText() if action != "new" else ""
        key = "group_" + action
        panel = Panel(self, self.t(key), 420)
        if action == "remove":
            panel.body.addWidget(label(self.t("group_question", name=old), "", True))
            panel.actions(self.t(key), "danger")
            if not panel.exec():
                return
            new = None
        else:
            panel.body.addWidget(label(self.t("group_name"), "section"))
            field = QLineEdit(old)
            field.setMaxLength(44)
            field.selectAll()
            panel.body.addWidget(field)
            ok = panel.actions(self.t(key))
            ok.setEnabled(False)
            field.textChanged.connect(lambda text: ok.setEnabled(bool(text.strip()) and text.strip() != old))
            if not panel.exec():
                return
            new = field.text().strip()
            if not new or any(new.casefold() == name.casefold() and name != old for name in self.groups):
                message(self, self.t("error"), self.t("group_exists"), True)
                return
        try:
            self.data.change_group(old, new)
        except (OSError, sqlite3.Error):
            message(self, self.t("error"), self.t("pc_failed"), True)
            return
        for groups in self.groups, self.pending:
            members = groups.pop(old, set())
            if new:
                groups[new] = members
        self.fill(new)

    def accept(self):
        try:
            for group, selected in self.pending.items():
                before = self.groups[group]
                if before != selected:
                    self.data.members(group, selected-before, before-selected)
                    self.groups[group] = selected
        except (OSError, sqlite3.Error):
            message(self, self.t("error"), self.t("pc_failed"), True)
            return
        super().accept()
