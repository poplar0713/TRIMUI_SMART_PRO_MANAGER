"""Main window and device lifecycle. The card is read-only until a user starts a transfer."""
from dataclasses import replace
from functools import partial
from html import escape
from pathlib import Path
import shutil
import sqlite3

from PySide6.QtCore import QSettings, QSize, QStandardPaths, Qt, QTimer, QUrl
from PySide6.QtGui import QDesktopServices, QKeySequence, QShortcut
from PySide6.QtWidgets import (
    QApplication, QFileDialog, QHBoxLayout, QLineEdit, QMainWindow,
    QMenu, QStackedWidget, QVBoxLayout, QWidget,
)

from . import cache_status, library, observations, personal, snapshots, transfer, pc_library
from .cache_text import cache_text
from .exchange import Audit, Exchange, audit_key
from .folders import FolderPath, LibraryFolders, registered, local_paths, accept_copy
from .library_text import language
from .organizer import Collections, Editor, apply_note
from .toolbox import SaveHistory, Tools, Trends
from .activity import read_activity
from .dashboard import Dashboard, duration
from .design import (
    Combo, LILAC, MINT, MUTED, Meter, button, console, icon, info_button, label,
    pretty_size, wordmark,
)
from .dialogs import Details, ImportSave, Install, Panel, Progress, confirm, message
from .emulator_browser import EmulatorBrowser
from .emulators import read_emulators
from .grid import Entry, Grid
from .guide import Guide
from .i18n import LANGUAGES, TEXT, translator
from .jobs import submit
from .updates import Updater


def detect(preferred):
    if preferred and library.is_card(preferred):
        choices = [preferred]
    else:
        choices = library.discover()
    if len(choices) != 1:
        return None, None, None, len(choices) > 1
    root = choices[0]
    return root, transfer.card_token(root), shutil.disk_usage(root), False


def index_card(root, token):
    games = library.scan(root)
    platforms = library.systems(root)
    if transfer.card_token(root) != token:
        raise transfer.TransferError("card", root)
    return [Entry(g, root) for g in games], platforms


def activity_directory():
    base = QStandardPaths.writableLocation(QStandardPaths.AppLocalDataLocation)
    return Path(base) / "activity" if base else None


def scan_card(root, token, directory, auto_vault=None):
    entries, platforms = index_card(root, token)
    emulators = read_emulators(root, platforms)
    history = read_activity(root, [entry.game for entry in entries])
    if transfer.card_token(root) != token:
        raise transfer.TransferError("card", root)
    try:
        if not directory or directory.resolve().is_relative_to(root.resolve()):
            raise OSError("No local storage")
        counts = observations.observe(history, directory, token)
        local_error = False
    except OSError:
        counts = observations.estimate(history)
        local_error = True
    stock = personal.stock_stars(root, [e.game for e in entries])
    try:
        if not directory or directory.resolve().is_relative_to(root.resolve()):
            raise OSError
        data = personal.LibraryData(directory, token)
        shelf = data.load(history, counts, stock)
    except (OSError, sqlite3.Error):
        data, shelf = None, personal.Shelf(stock)
    capture = None
    if auto_vault:
        try:
            capture = snapshots.capture(root, token, [e.game for e in entries], auto_vault)
        except (OSError, transfer.TransferError, sqlite3.Error) as exc:
            capture = exc
    reports = cache_status.inspect_games(root, token, (entry.game for entry in entries))
    transfer._check(root, token)
    return entries, platforms, history, counts, local_error, emulators, data, shelf, capture, reports


class Manager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TRIMUI Smart Pro Manager")
        self.setAcceptDrops(True)
        self.setMinimumSize(920, 560)
        screen = self.screen().availableGeometry()
        self.resize(min(1280, screen.width() - 40), min(824, screen.height() - 60))
        self.settings = QSettings()
        self.activity_path = activity_directory()
        self.lang = self.settings.value("language", "ko")
        if self.lang not in LANGUAGES:
            self.lang = "ko"
        self.t = translator(self.lang)
        self.vault = Path(self.settings.value("vault", str(pc_library.DEFAULT_VAULT)))
        self.root = self.token = self.manual = self.disk = None
        self.failed_card = None
        self.guide = self.progress = None
        self.shelf = personal.Shelf()
        self.pc_shelf = personal.Shelf()
        self.pc_data = None
        self.pc_issues = []
        self.vault_again = False
        self.data = None
        self.history = None
        self.capturing = False
        self.page = "games"
        self.group = None
        self.games, self.copies, self.platforms = [], [], {}
        self.cache_reports, self.cache_missing = {}, {}
        self.initial = True
        self.poll_busy = self.scan_busy = self.vault_busy = self.multiple = False
        self.closed = False
        self.build()
        self.localize()
        self.timer = QTimer(self, interval=3000)
        self.timer.timeout.connect(self.poll)
        self.timer.start()
        QShortcut(QKeySequence("F1"), self, activated=self.context_help)
        QShortcut(QKeySequence("F5"), self, activated=self.refresh)
        QShortcut(QKeySequence("Ctrl+F"), self, activated=self.focus_search)
        self.poll()
        self.read_vault()

    def build(self):
        shell = QWidget()
        self.setCentralWidget(shell)
        row = QHBoxLayout(shell)
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(0)
        side = QWidget(objectName="side")
        side.setFixedWidth(225)
        nav = QVBoxLayout(side)
        nav.setContentsMargins(17, 24, 17, 19)
        nav.setSpacing(4)
        logo = QHBoxLayout()
        logo.setSpacing(9)
        device = label()
        device.setPixmap(console(1, False).copy(14, 7, 48, 23).scaledToWidth(50))
        logo.addSpacing(5)
        logo.addWidget(device)
        brand = label()
        brand.setPixmap(wordmark())
        logo.addWidget(brand)
        logo.addStretch()
        nav.addLayout(logo)
        sub = label("SMART PRO   /   MANAGER")
        sub.setStyleSheet("color:#b3a3df;font: bold 12px Consolas;letter-spacing:1px;padding-left:5px;")
        nav.addWidget(sub)
        self.updates = Updater(self)
        nav.addWidget(self.updates.button)
        nav.addSpacing(5)
        self.nav = {}
        for key in ("games", "emulators", "dashboard", "backups", "sync", "toolbox", "guide"):
            btn = button("", lambda checked=False, k=key: self.exchange() if k == "sync" else self.navigate(k), "nav")
            btn.setCheckable(key != "sync")
            btn.setIconSize(QSize(20, 20))
            self.nav[key] = btn
            nav.addWidget(btn)
        nav.addStretch()
        self.mini = label()
        self.mini.setPixmap(console(3).scaledToWidth(181))
        self.mini.setAlignment(Qt.AlignCenter)
        nav.addWidget(self.mini)
        self.device = label("SMART PRO")
        self.device.setStyleSheet("font-weight:700; font-size:15px;")
        self.status = label()
        nav.addWidget(self.device)
        nav.addWidget(self.status)
        nav.addSpacing(4)
        self.meter = Meter()
        self.space = label()
        self.total = label("", "note")
        nav.addWidget(self.meter)
        nav.addWidget(self.space)
        nav.addWidget(self.total)
        self.select = button("", self.select_card, "link")
        nav.addWidget(self.select)
        nav.addSpacing(7)
        self.languages = Combo()
        self.languages.setMaxVisibleItems(13)
        for code, name in LANGUAGES.items():
            self.languages.addItem(icon("lang"), " " + name, code)
        self.languages.setCurrentIndex(self.languages.findData(self.lang))
        self.languages.currentIndexChanged.connect(self.change_language)
        nav.addWidget(self.languages)
        row.addWidget(side)
        self.stack = QStackedWidget()
        row.addWidget(self.stack, 1)
        self.library_page = QWidget()
        self.stack.addWidget(self.library_page)
        body = QVBoxLayout(self.library_page)
        body.setSpacing(16)
        body.setContentsMargins(32, 28, 23, 18)
        top = QHBoxLayout()
        top.setSpacing(12)
        top.setContentsMargins(0, 0, 10, 0)
        self.back = button("", lambda: self.navigate("emulators"), symbol="back")
        self.back.setFixedWidth(42)
        self.back.setStyleSheet("padding:0;")
        top.addWidget(self.back)
        self.heading = label("", "heading")
        top.addWidget(self.heading)
        self.count = label("", "number")
        top.addWidget(self.count, 0, Qt.AlignVCenter)
        self.info = info_button(self.explain_group)
        top.addWidget(self.info)
        top.addStretch()
        self.more = button("•••", self.library_menu)
        self.more.setFixedWidth(44)
        self.more.setStyleSheet("padding:0;")
        top.addWidget(self.more)
        self.reload = button("", self.refresh, symbol="refresh")
        self.reload.setFixedWidth(44)
        self.reload.setStyleSheet("padding:0;")
        top.addWidget(self.reload)
        self.action = button("", self.page_action, "primary")
        self.action.setIconSize(QSize(20, 20))
        top.addWidget(self.action)
        body.addLayout(top)
        self.location = QWidget(objectName="vaultRow")
        self.location.setStyleSheet("""
            QWidget#vaultRow {background:#1a1e2c; border:1px solid #32394e; border-radius:9px;}
            QWidget#vaultRow QLabel {background:transparent;}
        """)
        loc = QHBoxLayout(self.location)
        loc.setContentsMargins(14, 3, 14, 3)
        loc.setSpacing(11)
        drive = label()
        drive.setPixmap(icon("drive", MINT).pixmap(21, 21))
        loc.addWidget(drive)
        self.folder_title = label("", "badge")
        loc.addWidget(self.folder_title)
        self.path = FolderPath()
        self.open_vault = button("", lambda: self.open_folder(self.vault), "link")
        loc.addWidget(self.path, 1)
        loc.addWidget(self.open_vault)
        body.addWidget(self.location)
        self.pc_warning = button("", self.show_pc_errors, "link", "alert")
        body.addWidget(self.pc_warning)
        self.cache_warning = button("", self.review_missing)
        self.cache_warning.setIcon(icon("alert", "#ffcc86"))
        self.cache_warning.setStyleSheet("""
            QPushButton {color:#ffda9f; background:#352b23; border:1px solid #72532e; min-height:34px;}
            QPushButton:hover {background:#503b28; border-color:#ffc980;}
        """)
        self.cache_warning.hide()
        body.addWidget(self.cache_warning)
        self.tools = QWidget()
        bar = QHBoxLayout(self.tools)
        bar.setContentsMargins(0, 3, 10, 3)
        bar.setSpacing(12)
        self.search = QLineEdit()
        self.search.addAction(icon("search"), QLineEdit.LeadingPosition)
        self.search.setClearButtonEnabled(True)
        self.system = Combo()
        self.order = Combo()
        self.scope = Combo()
        self.scope.setSizeAdjustPolicy(Combo.AdjustToMinimumContentsLengthWithIcon)
        self.scope.currentIndexChanged.connect(self.filter)
        self.search.textChanged.connect(self.filter)
        self.system.currentIndexChanged.connect(self.filter)
        self.order.currentIndexChanged.connect(self.filter)
        bar.addWidget(self.search, 1)
        bar.addWidget(self.scope)
        bar.addWidget(self.system)
        bar.addWidget(self.order)
        body.addWidget(self.tools)
        self.content = QStackedWidget()
        body.addWidget(self.content, 1)
        self.grid = Grid()
        self.grid.clicked.connect(self.show_details)
        self.grid.activated.connect(self.show_details)
        self.content.addWidget(self.grid)
        self.empty = QWidget()
        blank = QVBoxLayout(self.empty)
        blank.setSpacing(15)
        blank.addStretch(4)
        self.hero = label()
        self.hero.setPixmap(console(5))
        self.headline = label("", "section")
        self.headline.setStyleSheet("font-size:21px;")
        self.explanation = label("", "muted", True)
        self.explanation.setAlignment(Qt.AlignCenter)
        self.explanation.setFixedWidth(530)
        self.prompt = button("", self.prompt_action, "primary")
        for w in (self.hero, self.headline, self.explanation, self.prompt):
            blank.addWidget(w, 0, Qt.AlignHCenter)
        blank.addStretch(6)
        self.content.addWidget(self.empty)
        self.dashboard = Dashboard(self)
        self.stack.addWidget(self.dashboard)
        self.browser = EmulatorBrowser(self)
        self.stack.addWidget(self.browser)
        self.toolbox = Tools(self)
        self.toolbox.zoom.set_step(self.settings.value("reading/size", 0, type=int))
        self.toolbox.zoom.changed.connect(self.resize_text)
        self.stack.addWidget(self.toolbox)

    def resize_text(self, step):
        self.settings.setValue("reading/size", step)
        if self.guide:
            self.guide.zoom.set_step(step)

    def context_help(self):
        if self.page == "guide":
            return
        topic = {
            "games": "find_game" if self.root else "connect_card",
            "backups": "restore" if any(entry.backup for entry in self.copies) else "library_folders",
            "emulators": "by_emulator",
            "dashboard": "history",
            "toolbox": "tools_overview",
        }[self.page]
        self.navigate("guide")
        self.guide.switch_book("app", topic=topic)

    def open_guide_screen(self, key):
        if key == "update":
            self.updates.open_panel()
        elif key == "sync":
            self.exchange()
        else:
            self.navigate(key)

    def focus_search(self):
        if self.page == "toolbox":
            return
        elif self.page == "emulators":
            self.browser.search.setFocus()
        elif self.page == "dashboard":
            self.dashboard.search.setFocus()
        elif self.page == "guide":
            self.guide.search.setFocus()
            self.guide.search.selectAll()
        else:
            self.search.setFocus()

    def change_language(self):
        self.lang = self.languages.currentData()
        self.t = translator(self.lang)
        self.settings.setValue("language", self.lang)
        self.localize()

    def localize(self):
        t = self.t
        self.lt = language(self.lang)
        rtl = self.lang == "ar"
        # New dialogs use the application direction. Keep drive letters and
        # paths in their usual reading order.
        QApplication.setLayoutDirection(Qt.RightToLeft if rtl else Qt.LeftToRight)
        self.setStyleSheet("""
            QPushButton#nav {padding-right:14px;}
            QWidget#side {border-right:none; border-left:1px solid #2a2e40;}
            QComboBox::drop-down {subcontrol-position: center left;}
        """ if rtl else "")
        for field in (self.device, self.path):
            field.setLayoutDirection(Qt.LeftToRight)
        self.back.setIcon(icon("forward" if rtl else "back"))
        for key, btn in self.nav.items():
            btn.setText("  " + self.lt("pc_library" if key == "backups" else key))
        self.search.setPlaceholderText(t("search"))
        self.reload.setToolTip(t("refresh") + "  (F5)")
        self.reload.setAccessibleName(t("refresh"))
        self.back.setToolTip(t("emulators"))
        self.back.setAccessibleName(t("emulators"))
        self.info.setToolTip(t("emu_info"))
        self.info.setAccessibleName(t("emu_info"))
        self.select.setText(t("select"))
        self.folder_title.setText(t("folder"))
        self.open_vault.setText(t("open"))
        if self.guide:
            self.guide.set_language(self.lang)
        self.dashboard.localize()
        self.browser.localize()
        self.updates.localize()
        self.toolbox.localize()
        self.update_device()
        self.navigate(self.page, self.group)

    def navigate(self, key, group=None):
        same = self.page == key and self.group == group
        self.group = group
        self.page = key
        t = self.t
        active = "emulators" if group else key
        for name, btn in self.nav.items():
            btn.setChecked(name == active)
            btn.setIcon(icon(name, LILAC if name == active else MUTED))
        if key == "toolbox":
            self.toolbox.localize()
            self.stack.setCurrentWidget(self.toolbox)
            return
        if key == "emulators":
            self.stack.setCurrentWidget(self.browser)
            return
        if key == "dashboard":
            self.stack.setCurrentWidget(self.dashboard)
            return
        if key == "guide":
            if not self.guide:
                self.guide = Guide(self.lang)
                self.guide.zoom.set_step(self.toolbox.zoom.size_step)
                self.guide.zoom.changed.connect(self.toolbox.zoom.set_step)
                self.guide.open_screen.connect(self.open_guide_screen)
                self.stack.addWidget(self.guide)
            self.stack.setCurrentWidget(self.guide)
            return
        self.stack.setCurrentWidget(self.library_page)
        pc = key == "backups"
        self.back.setVisible(bool(group))
        self.action.setText(" " + self.lt("manage_folders" if pc else "add"))
        self.action.setIcon(icon("folder" if pc else "plus", "#171426"))
        self.more.setToolTip(self.lt("audit" if pc else "batch"))
        self.more.setAccessibleName(self.more.toolTip())
        self.location.setVisible(pc)
        self.path.show_path(self.vault)
        if not same:
            self.search.clear()
            self.system.setCurrentIndex(-1)
            self.scope.setCurrentIndex(0)
        self.fill_combo(self.order, [(t(k), k) for k in
                                    (["latest", "title", "size"] if pc else ["title", "size"])],
                        self.order.currentData() if same else None)
        self.fill_systems()
        if pc and not same:
            self.read_vault()

    @staticmethod
    def fill_combo(combo, pairs, previous):
        combo.blockSignals(True)
        combo.clear()
        for name, key in pairs:
            combo.addItem(name, key)
        combo.setCurrentIndex(max(0, combo.findData(previous)))
        widest = max(combo.fontMetrics().horizontalAdvance(text) for text, _ in pairs)
        combo.setFixedWidth(min(220, max(136, widest + 60)))
        combo.blockSignals(False)

    def fill_systems(self):
        items = self.copies if self.page == "backups" else self.games
        names = self.browser.groups.get(self.group) or sorted({item.game.system for item in items})
        single = bool(self.group and len(names) == 1)
        self.system.setVisible(not single)
        choices = [] if single else [(self.t("all"), "")]
        self.fill_combo(self.system, choices + [(n, n) for n in names], self.system.currentData())
        self.scope.setVisible(True)
        filters = [(self.t(k), k) for k in ("shelf_all", "favorites", "recent", "added",
                                               "missing_art", "finished_game", "notebook")
                   if self.page == "games" or k not in ("recent", "added")]
        if self.page == "backups":
            filters += [(self.t("backups"), "archives"), (self.lt("sources"), "sources")]
        shelf = self.pc_shelf if self.page == "backups" else self.shelf
        filters += [("▸ " + name, "group/" + name) for name in shelf.groups]
        self.fill_combo(self.scope, filters, self.scope.currentData())
        self.scope.setFixedWidth(165 if self.width() > 1020 else 140)
        self.set_heading()
        self.filter()

    def set_heading(self):
        if self.group in self.browser.groups:
            name = self.browser.title(self.group)
            width = max(220, self.width() - 720)
            self.heading.setText(self.heading.fontMetrics().elidedText(name, Qt.ElideRight, width))
            self.heading.setToolTip(escape(name))
        else:
            self.heading.setText(self.lt("pc_library" if self.page == "backups" else self.page))
            self.heading.setToolTip("")

    def explain_group(self):
        code = self.system.currentData()
        self.browser.explain((code,) if code else self.browser.groups.get(self.group, ()))

    def review_missing(self):
        if self.cache_missing:
            code = self.system.currentData()
            first = next((g for g in self.cache_missing.values() if g.system == code),
                         next(iter(self.cache_missing.values())))
            self.tool("repair", game=first)

    def filter(self):
        if self.page in ("guide", "dashboard", "emulators", "toolbox"):
            return
        pc = self.page == "backups"
        items = self.copies if pc else self.games
        self.pc_warning.setVisible(pc and bool(self.pc_issues))
        self.pc_warning.setText(f"{self.lt('unreadable')}   ·   {len(self.pc_issues)}")
        self.cache_warning.setVisible(not pc and bool(self.cache_missing) and not self.scan_busy)
        if self.cache_missing:
            warning = cache_text(self.lang, "missing", n=len(self.cache_missing))
            self.cache_warning.setText(warning + "     ·     " + cache_text(self.lang, "tab"))
        self.more.setVisible(pc or bool(self.root))
        codes = self.browser.groups.get(self.group, ())
        if self.group:
            items = [item for item in items if item.game.system in codes]
        t = self.t
        self.reload.setEnabled(not (self.vault_busy if pc else self.scan_busy or self.poll_busy))
        code = self.system.currentData()
        can_add = bool(self.root and self.platforms and not self.scan_busy and
                       (not code or code in self.platforms) and
                       (not self.group or any(code in self.platforms for code in codes)))
        self.action.setVisible(pc or can_add)
        self.action.setEnabled(not (pc and self.capturing))
        self.tools.setVisible(bool(items))
        self.count.setVisible(bool(items))
        text = self.search.text().casefold().strip()
        self.info.setVisible(not pc and bool(codes or code in self.browser.metadata))
        scope = self.scope.currentData()
        shelf = self.pc_shelf if pc else self.shelf
        self.scope.setToolTip(escape(self.scope.currentText()))
        visible = items
        if scope == "favorites":
            visible = [e for e in items if e.starred]
        elif scope == "missing_art":
            visible = [e for e in items if not e.cover]
        elif scope == "archives":
            visible = [e for e in items if e.backup]
        elif scope == "sources":
            visible = [e for e in items if e.source]
        elif scope in ("finished_game", "notebook"):
            visible = [e for e in items if (n := shelf.notes.get(e.library_key))
                       and (n.completed if scope == "finished_game" else bool(n.memo))]
        elif scope in ("recent", "added"):
            allowed = {entry.game.rom: entry for entry in items}
            visible = [allowed[r.game.rom] for r in self.dashboard.ordered[scope] if r.game.rom in allowed]
        elif scope and scope.startswith("group/"):
            members = shelf.groups.get(scope[6:], ())
            visible = [e for e in items if e.library_key in members]
        chronological = scope in ("recent", "added")
        self.order.setEnabled(not chronological)
        rows = [e for e in visible if (not code or e.game.system == code) and
                (not text or text in e.title.casefold() or text in e.game.rom.casefold())]
        if not chronological and self.order.currentData() == "size":
            rows.sort(key=lambda e: -e.game.size)
        elif not chronological and self.order.currentData() == "title" and (pc or self.shelf.notes):
            rows.sort(key=lambda e: e.title.casefold())
        self.count.setText(f"{len(rows):,}")
        if pc:
            on_card = {e.game.rom.casefold() for e in self.games}
            rows = [replace(e, status=self.pc_status(e, on_card)) for e in rows]
        elif self.cache_missing:
            status = cache_text(self.lang, "tab")
            rows = [replace(e, status=status) if e.game.rom in self.cache_missing else e for e in rows]
        self.grid.entries.replace(rows)
        self.grid.refresh_size()
        if rows:
            self.content.setCurrentWidget(self.grid)
            return
        title, info, prompt = "empty", "", "reset"
        if pc and not items:
            title = "loading" if self.vault_busy else "no_backup"
            info, prompt = ("", "") if self.vault_busy else ("backup_hint", "games")
        elif not pc and not items:
            if self.initial or self.scan_busy:
                title, prompt = ("checking" if self.initial else "scanning"), ""
            elif self.multiple:
                title, info, prompt = "multiple", "choose", "select"
            elif not self.root:
                title, info, prompt = "connect", "how", "select"
            elif self.group:
                title, prompt = "emu_no_games", "add" if can_add else ""
            else:
                title, prompt = "no_games", "add" if self.platforms else "select"
        self.content.setCurrentWidget(self.empty)
        self.headline.setText(t(title))
        self.explanation.setVisible(bool(info))
        self.explanation.setText(self.lt("source_help") if pc and not items else t(info) if info else "")
        if pc and not items and not self.vault_busy:
            self.headline.setText(self.lt("pc_empty"))
            prompt = "add_folder"
        self.prompt.setVisible(bool(prompt))
        self.prompt.setEnabled(not (pc and self.capturing))
        self.prompt.setText(self.lt(prompt) if prompt else "")
        self.prompt_key = prompt

    def prompt_action(self):
        if self.prompt_key == "select":
            self.select_card()
        elif self.prompt_key == "games":
            self.navigate("games")
        elif self.prompt_key == "add_folder":
            folder = QFileDialog.getExistingDirectory(self, self.lt("add_folder"))
            if folder:
                self.manage_folders([Path(folder)])
        elif self.prompt_key == "add":
            self.page_action()
        else:
            self.search.clear()
            self.system.setCurrentIndex(0)
            self.scope.setCurrentIndex(0)

    def update_device(self):
        online = bool(self.root)
        self.status.setText("●  " + self.t("connected" if online else "not_connected"))
        if self.capturing:
            self.status.setText(self.t("working"))
        self.status.setStyleSheet(f"color:{MINT if online else MUTED};font-weight:600;")
        self.device.setText("SMART PRO" + (f"    {self.root.drive or 'SD'}" if online else ""))
        self.device.setToolTip(str(self.root or ""))
        self.mini.setVisible(online and self.height() >= 840)
        for w in (self.meter, self.space, self.total):
            w.setVisible(online)
        if online:
            self.meter.fraction = self.disk.used / max(1, self.disk.total)
            self.meter.update()
            self.space.setText(self.t("free", n=pretty_size(self.disk.free)))
            self.total.setText(self.t("total", n=pretty_size(self.disk.total)))

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if hasattr(self, "scope"):
            self.scope.setFixedWidth(165 if self.width() > 1020 else 140)
        if hasattr(self, "nav"):
            for btn in self.nav.values():
                btn.setStyleSheet("QPushButton#nav{min-height:29px;}" if self.height() < 715 else "")
        if hasattr(self, "mini"):
            self.mini.setVisible(bool(self.root) and self.height() >= 840)
        if self.group and hasattr(self, "browser"):
            self.set_heading()

    def select_card(self):
        menu = QMenu(self)
        for root in library.discover():
            menu.addAction(str(root), partial(self.set_root, root))
        if menu.actions():
            menu.addSeparator()
            menu.addAction(self.t("select") + "…", self.pick_directory)
            menu.exec(self.cursor().pos())
        else:
            self.pick_directory()
        menu.deleteLater()

    def pick_directory(self):
        chosen = QFileDialog.getExistingDirectory(self, self.t("choose"))
        if chosen:
            self.set_root(Path(chosen))

    def set_root(self, root):
        if not library.is_card(root):
            self.failure(transfer.TransferError("card", root))
            return
        self.manual = root
        self.refresh()

    def refresh(self):
        if self.progress:
            return
        if self.page == "backups":
            self.read_vault()
        self.poll(True)

    def poll(self, force=False):
        if self.updates.busy:
            return
        if self.closed or self.progress or self.scan_busy or self.poll_busy:
            if force and not self.closed and not self.progress:
                QTimer.singleShot(250, self.refresh)
            return
        self.poll_busy = True
        submit(partial(detect, self.manual), partial(self.detected, force))

    def detected(self, force, result, error):
        self.poll_busy = False
        if self.closed or self.progress:
            return
        if self.page == "games":
            self.reload.setEnabled(True)
        root, token, disk, multi = result or (None, None, None, False)
        if not force and root and self.failed_card == (root, token):
            return
        self.failed_card = None
        changed = self.initial or (root, token, multi) != (self.root, self.token, self.multiple)
        self.root, self.token, self.disk, self.multiple = root, token, disk, multi
        self.initial = False
        self.update_device()
        if force or changed:
            self.games, self.platforms = [], {}
            self.cache_reports, self.cache_missing = {}, {}
            self.data = self.history = None
            self.shelf = personal.Shelf()
            if changed:
                self.scope.setCurrentIndex(0)
            if changed and self.page != "backups":
                self.grid.entries.replace([])
                self.count.setText("0")
            self.grid.clear_cache()
            if root:
                self.scan_busy = True
                self.capturing = changed and self.auto_enabled()
                if self.capturing:
                    self.status.setText(self.t("working"))
                    self.updates.button.setEnabled(False)
                submit(partial(scan_card, root, token, self.activity_path,
                               self.vault if self.capturing else None), self.scanned)
            self.toolbox.localize()
            self.dashboard.load(reset=changed)
            self.browser.load(reset=changed)
            if changed and self.group:
                self.navigate("emulators")
            if self.page == "games":
                if changed:
                    self.search.clear()
                    self.system.setCurrentIndex(0)
                self.filter()
            elif self.page == "backups":
                self.filter()
        if error and force:
            self.failure(error)

    def scanned(self, result, error):
        self.scan_busy = self.capturing = False
        if self.closed:
            return
        self.updates.button.setEnabled(True)
        if error:
            self.failed_card = (self.root, self.token)
            self.token = self.root = self.disk = None
            self.update_device()
            self.dashboard.load(reset=True)
            self.browser.load(reset=True)
        else:
            (self.games, self.platforms, self.history, counts, local_error, emulators,
             self.data, self.shelf, capture, self.cache_reports) = result
            self.cache_missing = {g.rom: g for report in self.cache_reports.values()
                                  for g in report.missing}
            self.update_device()
            self.apply_notes(counts, local_error)
            self.browser.load(emulators)
            if isinstance(capture, Exception):
                self.status.setText(self.t("snap_failed"))
                self.failure(capture)
            elif capture is not None:
                self.status.setText(self.t("captured", n=capture))
        self.toolbox.localize()
        if self.group and self.group not in self.browser.groups:
            self.navigate("emulators")
        if self.page == "games":
            self.fill_systems()
        elif self.page == "backups":
            self.filter()
        if error and not isinstance(error, FileNotFoundError):
            self.failure(error)

    def apply_notes(self, counts, local_error):
        self.games = [apply_note(e, self.shelf) for e in self.games]
        notes = self.shelf.notes
        records = tuple(replace(r, label=note.alias) if (note := notes.get(r.game.rom)) and note.alias
                        else r for r in self.history.records)
        self.dashboard.load(self.root, replace(self.history, records=records), counts, local_error)

    def auto_key(self):
        return "autoSave/" + personal.card_id(self.token)

    def auto_enabled(self):
        return self.settings.value(self.auto_key(), False, type=bool)

    def run_dialog(self, dialog):
        # Suspend drive detection and app replacement for the entire operation.
        self.progress = dialog
        try:
            return dialog.exec()
        finally:
            self.progress = None
            dialog.deleteLater()

    def tool(self, key, game=None):
        if self.progress or self.updates.busy or self.capturing:
            return
        if key == "device_info":
            from .device import DeviceDialog
            self.run_dialog(DeviceDialog(self.root, self.lang, self))
        elif key == "wireless":
            from .wifi import WifiDialog
            self.run_dialog(WifiDialog(self.lang, self))
        elif key == "inspect":
            from .inspector import InspectorDialog
            self.run_dialog(InspectorDialog(self.root, self.lang, self,
                            system=game.system if game else "", path=self.root / game.rom if game else None))
        elif not self.root or self.scan_busy:
            return
        elif key in ("lists", "repair"):
            from .game_lists import GameLists
            d = GameLists(self, game=game, repair=key == "repair")
            self.run_dialog(d)
            if d.changed:
                self.refresh()
        elif key == "organize" and self.data:
            self.run_dialog(Collections(self))
            self.fill_systems()
        elif key == "period":
            self.run_dialog(Trends(self))
        elif key == "snapshots":
            d = SaveHistory(self)
            if self.run_dialog(d) and d.operation:
                self.start(self.root, self.token, d.operation)
        elif key == "artwork":
            from .artwork import ArtworkDialog
            d = ArtworkDialog(self.root, [e.game for e in self.games], self.lang, self, game=game)
            self.run_dialog(d)
            if d.changed:
                self.refresh()
        elif key == "storage":
            self.storage()

    def storage(self, needed=0, protected=()):
        from .storage import StorageDialog
        if self.scan_busy or not self.root or self.progress:
            return
        games = [e.game for e in self.games]
        stars = [e.game for e in self.games if e.starred]
        locked = [g for g in games if any(path.casefold() in protected for path in g.files)]
        d = StorageDialog(self.root, games, self.lang, self, needed=needed,
                          favorites=stars, protected=locked)
        self.run_dialog(d)
        self.read_vault()
        if d.changed:
            self.refresh()

    def read_vault(self):
        if self.vault_busy:
            self.vault_again = True
            return
        if self.closed:
            return
        self.vault_busy = True
        submit(partial(pc_library.read_library, self.vault, tuple(registered(self.settings).items())),
               partial(self.vault_loaded, self.vault))

    def vault_loaded(self, vault, items, error):
        self.vault_busy = False
        if self.closed:
            return
        if vault != self.vault or self.vault_again:
            self.vault_again = False
            self.read_vault()
            return
        backups, loose, errors, broken = items or ([], [], [], [])
        self.pc_issues = errors + [str(p) for p in broken]
        self.copies = [Entry(item.game, item.root, item) for item in backups]
        self.copies.extend(Entry(i.game, i.path.parent, source=i.path, local_cover=i.cover) for i in loose)
        try:
            if not self.activity_path:
                raise OSError
            self.pc_data = personal.LibraryData(self.activity_path, ("pc", str(vault)))
            self.pc_shelf = self.pc_data.load(None, {}, set(), offline=[e.library_key for e in self.copies])
        except (OSError, sqlite3.Error):
            self.pc_data, self.pc_shelf = None, personal.Shelf()
        self.apply_pc_notes()
        if self.page == "backups":
            self.grid.clear_cache()
            self.fill_systems()
            if error:
                self.failure(error)

    def pc_status(self, entry, on_card):
        if not self.root or self.scan_busy:
            return entry.date or "PC"
        status = self.lt("linked" if entry.game.rom.casefold() in on_card else "pc")
        return f'{entry.date[:10]}  ·  {status}' if entry.backup else status

    def apply_pc_notes(self):
        updated = []
        for entry in self.copies:
            entry = apply_note(entry, self.pc_shelf)
            cover = self.settings.value("pc/art/" + personal.key(entry.library_key))
            if cover:
                entry = replace(entry, local_cover=Path(cover))
            updated.append(entry)
        self.copies = updated

    def pc_note(self, item):
        if self.pc_data and self.run_dialog(Editor(self, item, pc=True)):
            self.apply_pc_notes()
            self.filter()

    def pc_cover(self, item):
        name, _ = QFileDialog.getOpenFileName(self, self.t("artwork"), "", "*.png *.jpg *.jpeg *.bmp *.webp")
        if name:
            from .images import read_image
            if read_image(Path(name)) is None:
                self.failure(transfer.TransferError("format", name))
                return
            self.settings.setValue("pc/art/" + personal.key(item.library_key), name)
            self.apply_pc_notes()
            self.grid.clear_cache()
            self.filter()

    def local_details(self, item):
        t = self.lt
        panel = Panel(self, item.title, 475)
        panel.body.addWidget(label(item.title, "section", True))
        panel.body.addWidget(label(item.game.system + "   ·   " + pretty_size(item.game.size), "badge"))
        panel.body.addWidget(label(str(item.source), "muted", True))
        from .inspector import InspectorDialog, title
        actions = [
            (t("install"), lambda: self.exchange([item.source], {item.source: item.game.system},
                                                   {item.source: item.cover}), bool(self.root)),
            (title(self.lang), lambda: self.run_dialog(InspectorDialog(
                self.root, self.lang, self, system=item.game.system, path=item.source)), True),
            (t("notebook"), lambda: self.pc_note(item), bool(self.pc_data)),
            (t("artwork"), lambda: self.pc_cover(item), True),
            (t("open"), lambda: self.open_folder(item.source.parent), True),
        ]
        for i, (text, _, enabled) in enumerate(actions, 1):
            b = button(text, lambda checked=False, index=i: panel.done(index), "primary" if i == 1 else "")
            b.setEnabled(enabled)
            b.setAutoDefault(False)
            panel.body.addWidget(b)
        panel.body.addWidget(button(t("close"), panel.reject, "link"))
        choice = panel.exec()
        if choice:
            actions[choice-1][1]()

    def manage_folders(self, paths=()):
        if self.progress or self.capturing or self.updates.busy:
            return
        if not self.run_dialog(LibraryFolders(self, paths)):
            return
        self.vault = Path(self.settings.value("vault"))
        self.path.show_path(self.vault)
        self.copies = []
        self.pc_data, self.pc_shelf, self.pc_issues = None, personal.Shelf(), []
        self.search.clear()
        self.system.setCurrentIndex(0)
        self.scope.setCurrentIndex(0)
        self.read_vault()
        self.filter()

    def show_pc_errors(self):
        message(self, self.lt("unreadable"), "\n".join(self.pc_issues[:8]), True)

    def library_menu(self):
        from .inspector import title
        from .game_lists import list_text
        t = self.lt
        menu = QMenu(self)
        if self.page == "backups":
            menu.addAction(t("organize"), self.pc_collections).setEnabled(bool(self.pc_data))
            menu.addSeparator()
            menu.addAction(t("audit"), lambda: self.run_dialog(Audit(self)))
            last = self.settings.value(audit_key(self.vault))
            if last:
                menu.addAction(t("stamp") + "   " + last).setEnabled(False)
        else:
            menu.addAction(t("batch"), self.batch)
            menu.addAction(t("add_folder"), self.batch_folder)
            menu.addAction(list_text(self.lang, "title"), lambda: self.tool("lists"))
        menu.addAction(title(self.lang), lambda: self.tool("inspect"))
        menu.exec(self.more.mapToGlobal(self.more.rect().bottomLeft()))
        menu.deleteLater()

    def pc_collections(self):
        if self.pc_data:
            self.run_dialog(Collections(self, pc=True))
            self.fill_systems()

    def batch(self):
        files, _ = QFileDialog.getOpenFileNames(self, self.lt("batch"))
        if files:
            self.exchange([Path(f) for f in files])

    def batch_folder(self):
        folder = QFileDialog.getExistingDirectory(self, self.lt("add_folder"))
        if folder:
            self.exchange([Path(folder)])

    def dragEnterEvent(self, event):
        if self.page in ("games", "backups") and local_paths(event):
            accept_copy(event)

    def dropEvent(self, event):
        paths = local_paths(event)
        if not paths or self.progress or self.capturing or self.updates.busy:
            return
        accept_copy(event)
        if self.page == "backups" or not self.root:
            self.navigate("backups")
            self.manage_folders(paths)
        elif self.page == "games":
            self.exchange(paths)

    def exchange(self, paths=None, overrides=None, covers=None):
        if self.progress or self.capturing or self.updates.busy:
            return
        if not self.root:
            message(self, self.lt("sync"), self.t("how"))
            return
        if self.scan_busy or (paths is None and self.vault_busy):
            message(self, self.lt("sync"), self.t("scanning"))
            return
        d = Exchange(self, paths, overrides, covers)
        self.run_dialog(d)
        if d.changed:
            self.read_vault()
            self.refresh()

    def open_folder(self, path):
        try:
            if path == self.vault:
                pc_library.validate_vault(path, registered(self.settings), self.root)
                path.mkdir(parents=True, exist_ok=True)
            if not path.is_dir() or not QDesktopServices.openUrl(QUrl.fromLocalFile(str(path))):
                raise OSError(str(path))
        except (OSError, transfer.TransferError) as exc:
            self.failure(exc)

    def page_action(self):
        if self.page == "backups":
            self.manage_folders()
        elif self.root and self.platforms:
            root, token = self.root, self.token
            current = self.system.currentData()
            if current and current not in self.platforms:
                return
            choices = self.platforms
            if self.group:
                codes = self.browser.groups.get(self.group, ())
                choices = {c: self.platforms[c] for c in codes if c in self.platforms}
                if not choices:
                    return
            dialog = Install(self, choices, current)
            if dialog.exec():
                rom = Path(dialog.rom.text())
                art = Path(dialog.art.text()) if dialog.art.text() else None
                code = dialog.system.currentText()
                self.start(root, token, partial(transfer.install, root, code, rom, art, reviewed=dialog.review),
                           installed=(code, f"Roms/{code}/{rom.name}"))

    def show_details(self, index):
        if self.progress or not index.isValid():
            return
        self.open_entry(self.grid.entries.items[index.row()])

    def open_entry(self, item):
        if self.progress:
            return
        root, token = self.root, self.token
        note = ""
        if item.source:
            self.local_details(item)
            return
        if not item.backup:
            item = apply_note(item, self.shelf)
            record = next((r for r in self.dashboard.activity.records if r.game == item.game), None)
            count = self.dashboard.counts.get(item.game.rom)
            facts = []
            if record and record.seconds is not None:
                facts.append(self.t("playtime") + "  " + duration(record.seconds))
            if count:
                facts.append(self.t("launches") + "  " + self.t("at_least", n=count))
            note = "    ·    ".join(facts)
        dialog = Details(self, item, note)
        if not dialog.exec():
            return
        key, game = dialog.action, item.game
        if not item.backup and (token != self.token or self.scan_busy):
            self.failure(transfer.TransferError("card"))
            return
        if key == "notebook":
            if item.backup:
                self.pc_note(item)
            elif self.data and self.run_dialog(Editor(self, item)):
                self.apply_notes(self.dashboard.counts, self.dashboard.local_error)
                self.filter()
        elif key in ("inspect", "lists", "repair"):
            self.tool(key, game)
        elif key == "local_cover":
            self.pc_cover(item)
        elif key == "artwork":
            self.tool("artwork", game)
        elif key == "open":
            self.open_folder(item.backup.root)
        elif key in ("backup", "archive"):
            if key == "archive" and not confirm(self, key, game, self.vault):
                return
            self.start(root, token, partial(transfer.backup, root, self.vault, game, remove=key == "archive"))
        elif key in ("restore", "restore_save"):
            if confirm(self, key, game, root):
                self.start(root, token, partial(transfer.restore, root, item.backup,
                           saves_only=key == "restore_save", overwrite_saves=True,
                           keep_shared_saves=key == "restore", expected_token=token),
                           installed=(game.system, game.rom) if key == "restore" else None)
        elif key == "import":
            name, _ = QFileDialog.getOpenFileName(self, self.t("import"))
            if name:
                save = ImportSave(self, game, Path(name))
                if save.exec():
                    self.start(root, token, partial(transfer.import_save, root, self.vault,
                               game, Path(name), save.slots.currentData(), overwrite_saves=True))

    def start(self, root, token, operation, *, installed=None):
        if self.updates.busy or self.capturing:
            return
        if not root or self.progress:
            self.failure(transfer.TransferError("card"))
            return

        lang = self.lang
        def run(report):
            if transfer.card_token(root) != token:
                raise transfer.TransferError("card", root)
            result = operation(progress=report)
            if installed:
                return cache_status.after_copy(root, token, [installed], lang)
            return result

        self.progress = Progress(self)
        self.progress.show()
        submit(run, self.finished, self.progress.report)

    def finished(self, result, error):
        self.progress.accept()
        self.progress = None
        self.read_vault()
        self.poll(True)
        if error:
            self.failure(error)
        else:
            body = result if isinstance(result, str) and result else self.t("updated")
            if isinstance(result, transfer.Backup):
                body = self.t("folder") + "\n" + str(result.folder)
            if type(result) is int:
                body = self.t("captured", n=result)
            message(self, self.t("success"), body)

    def failure(self, error):
        code = "err_" + getattr(error, "code", "io")
        body = self.t(code if code in TEXT else "err_io")
        detail = getattr(error, "detail", str(error))
        if detail:
            body += "\n\n" + str(detail)
        message(self, self.t("error"), body, True)

    def closeEvent(self, event):
        if self.progress or self.capturing or self.updates.busy:
            event.ignore()
            return
        self.closed = True
        self.timer.stop()
        self.grid.clear_cache()
        super().closeEvent(event)
