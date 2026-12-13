"""Browse the games on a card by launcher or by target system."""
from collections import Counter, defaultdict
from html import escape
from functools import partial

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame, QGridLayout, QHBoxLayout, QLineEdit, QPushButton, QScrollArea,
    QSizePolicy, QStackedWidget, QVBoxLayout, QWidget,
)

from .design import button, console, icon, info_button, label
from .dialogs import Panel
from .emulators import Emulator
from .machine_art import machine_icon
from .platforms import describe, known


def system_id(meta):
    return meta.code if known(meta.code) or not known(meta.folder) else meta.folder


def engine_name(meta):
    # Stock performance and normal profiles use the same emulator. The info
    # dialog still shows the exact launch choices for each folder.
    name = meta.engine.removesuffix(" Performance Mode")
    return {"fbneo": "FBNeo", "gambatte": "Gambatte"}.get(name.casefold(), name)


def game_count(t, n):
    return t("one_game") if n == 1 else t("game_total", n=f"{n:,}")


class EmulatorInfo(Panel):
    def __init__(self, manager, codes):
        t, browser = manager.t, manager.browser
        super().__init__(manager, t("emu_info"), 500)
        self.setFixedWidth(500)
        self.body.addWidget(label(t("emu_info"), "section"))
        scroll = QScrollArea()
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        content = QWidget()
        stack = QVBoxLayout(content)
        stack.setContentsMargins(0, 0, 14, 2)
        stack.setSpacing(11)
        for i, code in enumerate(codes):
            meta = browser.metadata[code]
            name, text = describe(system_id(meta), manager.lang)
            if i:
                rule = QFrame()
                rule.setFixedHeight(1)
                rule.setStyleSheet("background:#373b51;")
                stack.addWidget(rule)
            head = QHBoxLayout()
            art = label()
            art.setPixmap(machine_icon(system_id(meta)))
            head.addWidget(art)
            head.addSpacing(5)
            head.addWidget(label(name, "section", True), 1)
            head.addWidget(label(game_count(t, browser.counts[code]), "badge"))
            stack.addLayout(head)
            stack.addWidget(label(text, "", True))
            rows = []
            if code.upper() != "BEST":
                rows.append(("emu_default", meta.engine or t("emu_unknown")))
                if meta.alternatives:
                    rows.append(("emu_options", " · ".join(meta.alternatives)))
            rows.append(("emu_folder", "Best/" if code.upper() == "BEST" else f"Roms/{code}/"))
            if meta.extensions:
                rows.append(("emu_formats", "  ".join("." + e for e in meta.extensions)))
            table = QGridLayout()
            table.setHorizontalSpacing(14)
            table.setVerticalSpacing(7)
            table.setColumnStretch(1, 1)
            for row, (key, value) in enumerate(rows):
                table.addWidget(label(t(key), "note"), row, 0, Qt.AlignTop)
                cell = label(value, "badge" if key == "emu_default" and meta.engine else "", True)
                cell.setTextInteractionFlags(Qt.TextSelectableByMouse)
                cell.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
                table.addWidget(cell, row, 1)
            stack.addLayout(table)
        stack.addStretch()
        scroll.setWidget(content)
        height = stack.heightForWidth(434) + 10
        scroll.setFixedHeight(min(height, max(215, min(manager.height() - 180, 500))))
        self.body.addWidget(scroll)
        self.body.addWidget(button(t("close"), self.accept, "primary"), 0, Qt.AlignRight)


class GroupTile(QPushButton):
    """The tile opens its library. Its separate, focusable info button explains it."""
    def __init__(self, browser, key, name, subtitle, code, count):
        super().__init__()
        t = browser.manager.t
        self.key = key
        self.setObjectName("emuTile")
        self.setCursor(Qt.PointingHandCursor)
        self.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)
        self.setStyleSheet("""
            QPushButton#emuTile {background:#1c2030; border:1px solid #31364a;
                                 border-radius:11px; padding:0; min-height:122px; max-height:122px;}
            QPushButton#emuTile:hover, QPushButton#emuTile:focus {
                background:#26293e; border-color:#ae94ff;}""")
        self.clicked.connect(lambda: browser.manager.navigate("games", key))
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 12, 13, 11)
        layout.setSpacing(4)
        head = QHBoxLayout()
        sprite = label()
        sprite.setPixmap(machine_icon(code))
        head.addWidget(sprite)
        head.addStretch()
        amount = game_count(t, count)
        head.addWidget(label(amount, "badge" if count else "note"))
        head.addSpacing(3)
        self.info = info_button(lambda: browser.explain(browser.groups.get(key)))
        tip = t("emu_info") + " · " + name
        self.info.setAccessibleName(tip)
        self.info.setToolTip(escape(tip))
        head.addWidget(self.info)
        layout.addLayout(head)
        self.lines = []
        for value, style in ((name, "section"), (subtitle, "note")):
            line = label("", style)
            line.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
            self.lines.append((line, value))
            layout.addWidget(line)
        self.setAccessibleName(f"{name} · {subtitle} · {amount}")
        self.setToolTip(escape(name + " · " + subtitle))

    def resizeEvent(self, event):
        super().resizeEvent(event)
        for line, text in self.lines:
            line.setText(line.fontMetrics().elidedText(text, Qt.ElideRight, self.width() - 32))


class EmulatorBrowser(QWidget):
    def __init__(self, manager):
        super().__init__()
        self.manager = manager
        self.metadata = {}
        self.counts = Counter()
        self.groups = {}
        self.tiles = []
        self.columns = 0
        self.mode = "by_engine"
        body = QVBoxLayout(self)
        body.setContentsMargins(32, 28, 23, 19)
        body.setSpacing(16)
        head = QHBoxLayout()
        head.setContentsMargins(0, 0, 10, 0)
        head.setSpacing(12)
        self.heading = label("", "heading")
        self.number = label("", "number")
        self.reload = button("", manager.refresh, symbol="refresh")
        self.reload.setFixedWidth(44)
        self.reload.setStyleSheet("padding:0;")
        head.addWidget(self.heading)
        head.addWidget(self.number)
        head.addStretch()
        head.addWidget(self.reload)
        body.addLayout(head)
        self.tools = QWidget()
        bar = QHBoxLayout(self.tools)
        bar.setContentsMargins(0, 3, 10, 3)
        bar.setSpacing(6)
        self.tabs = {}
        for mode in ("by_engine", "by_system"):
            tab = button("", partial(self.change_mode, mode))
            tab.setCheckable(True)
            tab.setStyleSheet("""
                QPushButton {padding:0 12px;color:#adb6cf;border:none;background:transparent;}
                QPushButton:hover {background:#22283a;}
                QPushButton:checked {background:#352e50;color:#d3c2ff;}""")
            self.tabs[mode] = tab
            bar.addWidget(tab)
        bar.addSpacing(8)
        self.search = QLineEdit()
        self.search.addAction(icon("search"), QLineEdit.LeadingPosition)
        self.search.setClearButtonEnabled(True)
        self.search.textChanged.connect(self.refresh_tiles)
        bar.addWidget(self.search, 1)
        body.addWidget(self.tools)
        self.pages = QStackedWidget()
        body.addWidget(self.pages, 1)
        self.scroll = QScrollArea()
        self.scroll.setFrameShape(QFrame.NoFrame)
        self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.canvas = QWidget()
        self.grid = QGridLayout(self.canvas)
        self.grid.setAlignment(Qt.AlignTop)
        self.grid.setContentsMargins(0, 0, 10, 0)
        self.grid.setSpacing(13)
        self.scroll.setWidget(self.canvas)
        self.pages.addWidget(self.scroll)
        self.blank = QWidget()
        empty = QVBoxLayout(self.blank)
        empty.addStretch(4)
        art = label()
        art.setPixmap(console(4))
        self.status = label("", "section", True)
        self.prompt = button("", self.prompt_action, "primary")
        for widget in (art, self.status, self.prompt):
            empty.addWidget(widget, 0, Qt.AlignHCenter)
        empty.addStretch(6)
        self.pages.addWidget(self.blank)
        self.hint = label("", "note", True)
        body.addWidget(self.hint)

    def prompt_action(self):
        if self.metadata:
            self.search.clear()
        else:
            self.manager.select_card()

    def load(self, metadata=None, *, reset=False):
        self.metadata = dict(metadata or {})
        self.counts = Counter(item.game.system for item in self.manager.games)
        groups = defaultdict(list)
        for code in sorted(self.counts.keys() | self.metadata.keys()):
            meta = self.metadata.setdefault(code, Emulator(code))
            engine = engine_name(meta)
            groups["by_system", code].append(code)
            # Unknown launchers and collections stay separate.
            key = engine.casefold() if engine else ("folder", code)
            groups["by_engine", key].append(code)
        self.groups = {k: tuple(v) for k, v in groups.items()}
        if reset:
            self.search.clear()
        self.localize()

    def localize(self):
        t, m = self.manager.t, self.manager
        self.heading.setText(t("emulators"))
        self.reload.setAccessibleName(t("refresh"))
        self.reload.setToolTip(t("refresh") + "  (F5)")
        self.reload.setEnabled(not (m.initial or m.scan_busy))
        self.search.setPlaceholderText(t("emu_search"))
        for key, tab in self.tabs.items():
            tab.setText(t(key))
        self.hint.setText(t("emu_hint"))
        self.change_mode(self.mode)

    def change_mode(self, mode):
        self.mode = mode
        for key, tab in self.tabs.items():
            tab.setChecked(key == mode)
        self.refresh_tiles()

    def title(self, key):
        meta = self.metadata[self.groups[key][0]]
        if key[0] == "by_engine" and meta.engine:
            return engine_name(meta)
        if not known(system_id(meta)):
            return meta.label or meta.code
        return describe(system_id(meta), self.manager.lang)[0]

    def refresh_tiles(self):
        m, t = self.manager, self.manager.t
        text = self.search.text().strip().casefold()
        results = []
        for key, codes in self.groups.items():
            if key[0] != self.mode:
                continue
            systems, search = [], []
            for code in codes:
                meta = self.metadata[code]
                systems.append(describe(system_id(meta), m.lang)[0])
                search.extend((code, meta.label, meta.folder, meta.engine))
            name = self.title(key)
            if text and not any(text in s.casefold() for s in [name, *systems, *search]):
                continue
            first = self.metadata[codes[0]]
            subtitle = " · ".join(systems) if self.mode == "by_engine" and first.engine else (
                " · ".join(filter(None, (first.code, engine_name(first)))))
            count = sum(self.counts[code] for code in codes)
            results.append((count, name, key, subtitle, system_id(first)))
        for tile in self.tiles:
            self.grid.removeWidget(tile)
            tile.hide()
            tile.deleteLater()
        self.tiles = []
        for count, name, key, sub, code in sorted(results, key=lambda r: (-r[0], r[1].casefold())):
            self.tiles.append(GroupTile(self, key, name, sub, code, count))
        self.arrange(force=True)
        self.scroll.verticalScrollBar().setValue(0)
        self.number.setText(str(len(results)))
        self.number.setVisible(bool(self.metadata))
        self.tools.setVisible(bool(self.metadata))
        self.hint.setVisible(bool(results))
        self.pages.setCurrentWidget(self.scroll if results else self.blank)
        if not results:
            status = ("emu_empty" if self.metadata else "checking" if m.initial else
                      "scanning" if m.scan_busy else "multiple" if m.multiple else
                      "no_games" if m.root else "connect")
            self.status.setText(t(status))
            self.prompt.setVisible(not (m.initial or m.scan_busy))
            self.prompt.setText(t("reset" if self.metadata else "select"))

    def arrange(self, force=False):
        columns = max(1, (self.width() - 62) // 276)
        if columns == self.columns and not force:
            return
        for col in range(max(self.columns, columns)):
            self.grid.setColumnStretch(col, int(col < columns))
        self.columns = columns
        for i, tile in enumerate(self.tiles):
            self.grid.addWidget(tile, i // columns, i % columns)
            tile.show()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.arrange()

    def explain(self, codes):
        if codes and all(code in self.metadata for code in codes):
            EmulatorInfo(self.manager, codes).exec()
