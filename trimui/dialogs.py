"""File choices, plain-text previews, and explicit confirmation for changes."""
from functools import partial
from html import escape
from pathlib import Path
from threading import Event

from PySide6.QtCore import Qt, QSize
from PySide6.QtWidgets import (
    QDialog, QFileDialog, QFrame, QHBoxLayout, QLineEdit, QListWidget, QListWidgetItem,
    QMenu, QProgressBar, QSizePolicy, QVBoxLayout,
)

from . import transfer
from .design import Combo, MINT, button, console, icon, info_button, label, pretty_size
from .jobs import submit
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
        extra = button("•••")
        extra.setFixedWidth(42)
        extra.setAutoDefault(False)
        extra.setStyleSheet("padding:0;min-height:26px;")
        extra.setAccessibleName(t("toolbox"))
        more = QMenu(extra)
        if entry.backup:
            more.addAction(t("notebook"), lambda: self.pick("notebook"))
            more.addAction(t("artwork"), lambda: self.pick("local_cover"))
        else:
            from .inspector import title as inspector_title
            from .game_lists import list_text
            more.addAction(inspector_title(parent.lang), lambda: self.pick("inspect"))
            more.addAction(list_text(parent.lang, "title"), lambda: self.pick("lists"))
        extra.clicked.connect(lambda: more.exec(extra.mapToGlobal(extra.rect().bottomLeft())))
        line.addWidget(extra)
        meta.addLayout(line)
        title = label(("★ " if entry.starred else "") + entry.title, "section", True)
        title.setMaximumWidth(345)
        title.setTextInteractionFlags(Qt.TextSelectableByMouse)
        meta.addWidget(title)
        meta.addWidget(label(entry.date or t("saves", n=len(g.saves)), "muted"))
        if not entry.backup and g.rom in getattr(parent, "cache_missing", {}):
            from .cache_text import cache_text
            repair = button(cache_text(parent.lang, "title"), lambda: self.pick("repair"), "link")
            repair.setIcon(icon("alert", "#ffcc86"))
            repair.setAutoDefault(False)
            meta.addWidget(repair, 0, Qt.AlignLeading)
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
            row = QHBoxLayout()
            for key in ("notebook", "artwork"):
                if key == "artwork" and g.cover:
                    continue
                btn = button(t(key), lambda checked=False, k=key: self.pick(k), "link", key)
                btn.setAutoDefault(False)
                btn.setEnabled(key == "artwork" or bool(parent.data))
                row.addWidget(btn)
            self.body.addLayout(row)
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


def _read_preview(root, token, system, rom, cover, cancel, lang):
    from . import bios, identify
    review = transfer.check_install(root, token, system, rom, cover, cancel)
    match = identify.identify(rom, cancel=cancel)
    return review, match, bios.summary(root, system, lang, rom)


class Install(Panel):
    def __init__(self, parent, platforms, current):
        super().__init__(parent, parent.t("add"), 520)
        self.setFixedWidth(540)
        compact = parent.screen().availableGeometry().height() < 710
        self.body.setSpacing(5 if compact else 8)
        self.body.setContentsMargins(22, 10 if compact else 16, 22, 10 if compact else 16)
        self.root, self.token = parent.root, parent.token
        self.emulators = parent.browser.metadata
        self.pending = None
        self.review = None
        self.platforms = platforms
        t = self.t
        self.body.addWidget(label(t("add"), "section"))
        system_row = QHBoxLayout()
        system_row.addWidget(label(t("system"), "muted"))
        self.engine = label("", "note")
        system_row.addStretch()
        system_row.addWidget(self.engine)
        self.compatibility = info_button(
            lambda: parent.browser.explain((self.system.currentText(),)), t("emu_info"))
        system_row.addWidget(self.compatibility)
        self.body.addLayout(system_row)
        self.system = Combo()
        self.system.addItems(sorted(platforms))
        if current in platforms:
            self.system.setCurrentText(current)
        self.body.addWidget(self.system)
        self.body.addWidget(label(t("rom"), "muted"))
        self.rom = self.picker(False)
        self.body.addWidget(label(t("art"), "muted"))
        self.art = self.picker(True)
        self.target = label("", "badge")
        self.target.setLayoutDirection(Qt.LeftToRight)
        self.target.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        self.body.addWidget(self.target)
        self.check_panel = QFrame(objectName="result")
        box = QVBoxLayout(self.check_panel)
        box.setContentsMargins(13, 7, 13, 12)
        box.setSpacing(5)
        row = QHBoxLayout()
        self.mark = label()
        row.addWidget(self.mark)
        self.status = label()
        row.addWidget(self.status, 1)
        self.retry = button(t("check_retry"), self.update_target, "link")
        self.retry.setStyleSheet("QPushButton {min-height:27px;font-size:13px;}")
        self.retry.setAutoDefault(False)
        row.addWidget(self.retry)
        box.addLayout(row)
        self.detail = label("", "", True)
        self.detail.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        box.addWidget(self.detail)
        self.cleanup = button(t("cleanup"), self.free_space, "link", "drive")
        self.cleanup.setAutoDefault(False)
        self.cleanup.hide()
        self.needed = 0
        self.protected = set()
        box.addWidget(self.cleanup)
        self.body.addWidget(self.check_panel)
        self.note = label(t("check_note"), "note", True)
        self.body.addWidget(self.note)
        self.commit = self.actions(t("install"))
        self.system.currentIndexChanged.connect(self.reset)
        self.rom.textChanged.connect(self.update_target)
        self.art.textChanged.connect(self.update_target)
        self.finished.connect(self.stop)
        self.reset()

    def reset(self):
        system = self.system.currentText()
        meta = self.emulators.get(system)
        self.compatibility.setVisible(bool(meta))
        launcher = meta.engine if meta else ""
        self.engine.setText(self.engine.fontMetrics().elidedText(launcher, Qt.ElideRight, 310))
        self.rom.setPlaceholderText("  ".join("." + e for e in self.platforms[system]))
        self.update_target()

    def stop(self):
        if self.pending:
            self.pending.set()
            self.pending = None

    def update_target(self):
        self.stop()
        self.cleanup.hide()
        self.review = None
        self.commit.setEnabled(False)
        self.commit.setText(self.t("install"))
        system = self.system.currentText()
        rom = Path(self.rom.text())
        path = f"→  Roms/{system}/{rom.name}"
        self.target.setText(self.target.fontMetrics().elidedText(path, Qt.ElideMiddle, 490))
        self.target.setToolTip(escape(path))
        self.check_panel.setVisible(bool(self.rom.text()))
        if not self.rom.text():
            self.note.hide()
            return
        self.show_result("wait", "")
        cover = Path(self.art.text()) if self.art.text() else None
        self.pending = Event()
        submit(partial(_read_preview, self.root, self.token, system, rom, cover, self.pending,
                       self.parentWidget().lang),
               partial(self.checked, self.pending))

    def checked(self, request, review, error):
        # The dialog may have closed or the user may have chosen a different file.
        if request.is_set() or self.pending is not request:
            return
        self.pending = None
        if error:
            if isinstance(error, transfer.InstallError):
                if error.reason == "space":
                    self.needed = error.need - error.free
                    self.protected = error.protected
                    self.cleanup.show()
                name = self.detail.fontMetrics().elidedText(error.detail, Qt.ElideMiddle, 195)
                detail = self.t("check_" + error.reason, system=self.system.currentText(),
                                name=name, need=pretty_size(error.need), free=pretty_size(error.free))
                if error.reason in ("zip_wrong", "extension"):
                    formats = self.platforms[self.system.currentText()]
                    if error.reason == "zip_wrong":
                        formats = [ext for ext in formats if ext not in ("zip", "7z")]
                    if formats:
                        detail += "   " + "  ".join("." + ext for ext in formats)
                elif error.reason == "empty":
                    detail += "  " + name
            elif isinstance(error, transfer.TransferError):
                detail = self.t("err_" + error.code)
            else:
                detail = self.t("err_io")
            self.show_result("block", detail)
            return
        self.review, match, bios = review
        passed = self.review.passed
        detail = [self.t("check_" + self.review.reason)]
        if match:
            from .inspect_text import tr
            if match.ambiguous:
                detail.append(tr(self.parentWidget().lang, "ambiguous"))
            else:
                detail.append("   ·   ".join(filter(None, (match.title, match.region, match.system))))
            passed = passed and match.strong and not match.ambiguous and match.system == self.system.currentText()
        if bios:
            from .bios import needs_review
            passed = passed and not needs_review(bios, self.parentWidget().lang)
            detail.append(bios)
        self.show_result("ok" if passed else "warn", "\n".join(detail))
        self.commit.setText(self.t("install" if passed else "check_copy"))
        self.commit.setEnabled(True)

    def free_space(self):
        manager = self.parentWidget()
        if manager.token != self.token or manager.root != self.root:
            manager.failure(transfer.TransferError("card"))
            return
        manager.storage(self.needed, self.protected)
        self.update_target()

    def show_result(self, state, detail):
        self.state = state
        color, symbol, background = {
            "wait": ("#c5b4ff", "clock", "#2b2842"),
            "ok": (MINT, "check", "#1a3135"),
            "warn": ("#ffcc86", "info", "#342c26"),
            "block": ("#ffacbf", "alert", "#382330"),
        }[state]
        self.check_panel.setStyleSheet(f"QFrame#result {{background:{background};border-radius:9px;}}")
        self.mark.setPixmap(icon(symbol, color).pixmap(20))
        self.status.setStyleSheet(f"font-weight:700;color:{color};")
        size = f"   ·   {pretty_size(self.review.size)}" if self.review else ""
        self.status.setText(self.t("check_" + state) + size)
        self.detail.setText(detail)
        self.detail.setVisible(bool(detail))
        self.retry.setVisible(state != "wait")
        self.note.setVisible(state in ("warn", "ok"))
        self.adjustSize()
        # An open picker grows after the first check. Keep the actions on screen.
        available = self.screen().availableGeometry()
        overflow = self.frameGeometry().bottom() - available.bottom()
        if self.isVisible() and overflow > 0:
            self.move(self.x(), max(available.top(), self.y() - overflow))

    def accept(self):
        if self.review is not None and self.commit.isEnabled():
            super().accept()

    def picker(self, cover):
        field = QLineEdit()
        field.setLayoutDirection(Qt.LeftToRight)
        field.setReadOnly(True)
        field.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)
        row = QHBoxLayout()
        row.addWidget(field, 1)

        def browse():
            exts = IMAGES if cover else self.platforms[self.system.currentText()]
            title = self.t("art" if cover else "rom")
            paths = " ".join("*." + ext for ext in exts)
            filters = f"{self.system.currentText()} ({paths})"
            if not cover:
                filters += f";;{self.t('check_all')} (*)"
            path, _ = QFileDialog.getOpenFileName(self, title, "", filters)
            if path:
                field.setText(path)
                field.setToolTip(escape(path))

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
