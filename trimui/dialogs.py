"""File choices, plain-text previews, and explicit confirmation for changes."""
from pathlib import Path

from PySide6.QtCore import Qt, QSize
from PySide6.QtWidgets import (
    QDialog, QFileDialog, QHBoxLayout, QLineEdit, QListWidget, QListWidgetItem,
    QProgressBar, QSizePolicy, QVBoxLayout,
)

from .design import Combo, MINT, button, console, icon, info_button, label, pretty_size
from .library import IMAGES
from .transfer import save_destination


class Panel(QDialog):
    def __init__(self, parent, title, width=510):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setWindowFlag(Qt.WindowContextHelpButtonHint, False)
        self.setMinimumWidth(width)
        self.t = parent.t
        self.body = QVBoxLayout(self)
        self.body.setContentsMargins(26, 24, 26, 24)
        self.body.setSpacing(13)
        self.finished.connect(self.deleteLater)

    def actions(self, affirmative, style="primary"):
        row = QHBoxLayout()
        cancel = button(self.t("cancel"), self.reject)
        cancel.setDefault(True)
        row.addWidget(cancel)
        row.addStretch()
        accept = button(affirmative, self.accept, style)
        accept.setAutoDefault(False)
        row.addWidget(accept)
        self.body.addLayout(row)
        return accept


def message(parent, title, text, error=False):
    dialog = Panel(parent, title, 450)
    top = QHBoxLayout()
    sign = label()
    sign.setPixmap(icon("alert" if error else "check", "#ff9aaf" if error else MINT).pixmap(25))
    top.addWidget(sign)
    top.addWidget(label(title, "section", True), 1)
    dialog.body.addLayout(top)
    info = label(text, "muted", True)
    info.setMaximumWidth(480)
    info.setTextInteractionFlags(Qt.TextSelectableByMouse)
    dialog.body.addWidget(info)
    dialog.body.addWidget(button(parent.t("close"), dialog.accept, "primary"), 0, Qt.AlignRight)
    dialog.exec()


def file_list(game, t, only_saves=False):
    listing = QListWidget()
    listing.setIconSize(QSize(16, 16))
    listing.setMinimumHeight(80)
    listing.setFixedHeight(min(156, 34 * len(game.files) + 24))
    for path in game.saves if only_saves else game.files:
        name = (f"[{t('shared')}]  " if path in game.shared else "") + path
        item = QListWidgetItem(icon("save", MINT), name) if path in game.saves else QListWidgetItem(name)
        item.setToolTip(name)
        listing.addItem(item)
    return listing


def confirm(parent, key, game, destination):
    t = parent.t
    dialog = Panel(parent, t(key), 530)
    dialog.body.addWidget(label(t(key), "section"))
    dialog.body.addWidget(label(game.title, "", True))
    archiving = key == "archive"
    dialog.body.addWidget(label(t("archive_text" if archiving else "replace"), "muted", True))
    if key == "restore" and set(game.shared).intersection(game.saves):
        dialog.body.addWidget(label(t("keep_shared"), "badge", True))
    dialog.body.addWidget(file_list(game, t, key == "restore_save"))
    dialog.body.addWidget(label(f"→  {destination}", "note", True))
    dialog.actions(t(key), "danger" if archiving else "primary")
    return bool(dialog.exec())


class Details(Panel):
    def __init__(self, parent, entry, activity_note=""):
        super().__init__(parent, entry.game.title, 540)
        self.action = None
        t, g = self.t, entry.game
        header = QHBoxLayout()
        art = label()
        art.setAlignment(Qt.AlignCenter)
        art.setFixedSize(140, 96)
        art.setStyleSheet("background:#242739;border-radius:8px;")
        pix = parent.grid.cache.get(entry.cover)
        art.setPixmap(pix.scaled(136, 92, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                      if pix else console(2, False))
        header.addWidget(art)
        header.addSpacing(9)
        meta = QVBoxLayout()
        emulator = None if entry.backup else parent.browser.metadata.get(g.system)
        line = QHBoxLayout()
        fields = [g.system]
        if emulator and emulator.engine:
            fields.append(emulator.engine)
        fields.append(pretty_size(g.size))
        line.addWidget(label("  ·  ".join(fields), "badge", True), 1)
        if emulator:
            self.info = info_button(lambda: parent.browser.explain((g.system,)), t("emu_info"))
            line.addWidget(self.info)
        meta.addLayout(line)
        title = label(g.title, "section", True)
        title.setMaximumWidth(345)
        title.setTextInteractionFlags(Qt.TextSelectableByMouse)
        meta.addWidget(title)
        meta.addWidget(label(entry.date or t("saves", n=len(g.saves)), "muted"))
        header.addLayout(meta, 1)
        self.body.addLayout(header)
        if activity_note:
            self.body.addWidget(label(activity_note, "badge", True))
        self.body.addWidget(label(t("files", n=len(g.files))))
        files = file_list(g, t)
        if parent.screen().availableGeometry().height() < 760:
            files.setFixedHeight(82)
            self.body.setContentsMargins(22, 14, 22, 12)
            self.body.setSpacing(7)
        self.body.addWidget(files)
        self.body.addWidget(label(t("save_hint"), "note", True))

        def add(key, style="", enabled=True):
            btn = button(t(key), lambda: self.pick(key), style)
            btn.setEnabled(enabled)
            btn.setAutoDefault(False)
            self.body.addWidget(btn)

        if entry.backup:
            online = parent.root is not None and not parent.scan_busy
            if not online:
                self.body.addWidget(label(t("connect"), "badge"))
            add("restore", "primary", online)
            if g.saves:
                add("restore_save", "", online)
            add("open")
        else:
            self.body.addWidget(label(t("folder") + "   " + str(parent.vault), "note", True))
            add("backup", "primary")
            add("import")
            if not g.removable:
                self.body.addWidget(label(t("locked"), "note", True))
            add("archive", "danger", g.removable)
        add("close", "link")

    def pick(self, key):
        self.action = key
        self.accept()


class Install(Panel):
    def __init__(self, parent, platforms, current):
        super().__init__(parent, parent.t("add"), 520)
        self.platforms = platforms
        t = self.t
        self.body.addWidget(label(t("add"), "section"))
        self.body.addWidget(label(t("system"), "muted"))
        self.system = Combo()
        self.system.addItems(sorted(platforms))
        if current in platforms:
            self.system.setCurrentText(current)
        self.body.addWidget(self.system)
        self.body.addWidget(label(t("rom"), "muted"))
        self.rom = self.picker(False)
        self.body.addWidget(label(t("art"), "muted"))
        self.art = self.picker(True)
        self.target = label("", "badge", True)
        self.body.addWidget(self.target)
        self.commit = self.actions(t("install"))
        self.system.currentIndexChanged.connect(self.reset)
        self.rom.textChanged.connect(self.update_target)
        self.reset()

    def reset(self):
        self.rom.clear()
        self.art.clear()
        self.rom.setPlaceholderText("  ".join("." + e for e in self.platforms[self.system.currentText()]))
        self.update_target()

    def update_target(self):
        self.target.setText(f"→  Roms/{self.system.currentText()}/{Path(self.rom.text()).name}")
        self.commit.setEnabled(bool(self.rom.text()))

    def picker(self, cover):
        field = QLineEdit()
        field.setReadOnly(True)
        field.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)
        row = QHBoxLayout()
        row.addWidget(field, 1)

        def browse():
            exts = IMAGES if cover else self.platforms[self.system.currentText()]
            title = self.t("art" if cover else "rom")
            paths = " ".join("*." + ext for ext in exts)
            path, _ = QFileDialog.getOpenFileName(self, title, "", f"{self.system.currentText()} ({paths})")
            if path:
                field.setText(path)
                field.setToolTip(path)

        row.addWidget(button(self.t("browse"), browse))
        if cover:
            clear = button("×", field.clear)
            clear.setAccessibleName(self.t("reset"))
            row.addWidget(clear)
        self.body.addLayout(row)
        return field


class ImportSave(Panel):
    def __init__(self, parent, game, source):
        super().__init__(parent, parent.t("import"), 510)
        t = self.t
        self.body.addWidget(label(t("import"), "section"))
        self.body.addWidget(label(game.title, "", True))
        self.body.addWidget(label(str(source), "muted", True))
        self.body.addWidget(label(t("choose_save")))
        self.slots = Combo()
        self.slots.setSizeAdjustPolicy(Combo.AdjustToMinimumContentsLengthWithIcon)
        ext = source.suffix.lower()
        automatic = save_destination(game, source)
        if automatic and automatic not in game.shared:
            self.slots.addItem(t("auto"), None)
        for name in game.saves:
            if name in game.shared:
                continue
            suffix = Path(name).suffix.lower()
            if suffix == ext or {ext, suffix} == {".sav", ".srm"}:
                self.slots.addItem(name, name)
                if Path(name).name.casefold() == source.name.casefold():
                    self.slots.setCurrentIndex(self.slots.count() - 1)
        self.body.addWidget(self.slots)
        self.preview = label("", "badge", True)
        self.body.addWidget(self.preview)

        def preview():
            dest = self.slots.currentData() or automatic
            self.preview.setText("→  " + dest if self.slots.count() else t("err_format"))

        self.slots.currentIndexChanged.connect(preview)
        preview()
        self.body.addWidget(label(t("replace"), "muted", True))
        self.actions(t("import")).setEnabled(self.slots.count() > 0)


class Progress(Panel):
    def __init__(self, parent):
        super().__init__(parent, parent.t("working"), 460)
        self.setWindowFlag(Qt.WindowCloseButtonHint, False)
        self.setWindowModality(Qt.ApplicationModal)
        self.body.addWidget(label(self.t("working"), "section"))
        self.body.addWidget(label(self.t("stay"), "muted", True))
        self.bar = QProgressBar()
        self.bar.setTextVisible(False)
        self.bar.setRange(0, 0)
        self.body.addWidget(self.bar)
        self.caption = label("", "note")
        self.body.addWidget(self.caption)

    def report(self, done, total):
        if done == total:
            self.bar.setRange(0, 0)
        else:
            self.bar.setRange(0, 1000)
            self.bar.setValue(int(1000 * done / max(1, total)))
        self.caption.setText(f"{pretty_size(done)}  /  {pretty_size(total)}")

    def reject(self):
        # In-flight operations cannot be dismissed with Escape.
        pass
