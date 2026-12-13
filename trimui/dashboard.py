"""A read-only view of the activity tied to the currently mounted library."""
from pathlib import Path

from PySide6.QtCore import QAbstractListModel, QModelIndex, QRect, QSize, Qt
from PySide6.QtGui import QColor, QPainter, QPainterPath
from PySide6.QtWidgets import (
    QBoxLayout, QFrame, QHBoxLayout, QLineEdit, QListView, QSizePolicy, QStackedWidget, QStyle,
    QStyledItemDelegate, QVBoxLayout, QWidget,
)

from .activity import Activity, Record
from .design import LILAC, MINT, MUTED, button, console, icon, label, pretty_size
from .dialogs import Panel
from .grid import Entry, Tiles

MODES = ("playtime", "recent", "added")
GOLD = "#ffca85"


def duration(seconds: int) -> str:
    hours, rest = divmod(seconds, 3600)
    return f"{hours:02d}:{rest // 60:02d}:{rest % 60:02d}"


def title(record: Record) -> str:
    return record.label or record.game.title


def stamp(when):
    return when.strftime("%Y-%m-%d   %H:%M") if when else ""


def source_name(record, t):
    if record.source == "stock":
        return t("stock")
    return "PPSSPP" if record.source == "ppsspp" else "RetroArch"


class Summary(QFrame):
    """Keep the three summary tiles the same width even for long titles."""
    def __init__(self, symbol, accent):
        super().__init__(objectName="metric")
        self.setStyleSheet("QFrame#metric {background:#1d2131; border:1px solid #30354a; border-radius:11px;}")
        box = QVBoxLayout(self)
        box.setContentsMargins(16, 13, 16, 14)
        box.setSpacing(4)
        heading = QHBoxLayout()
        mark = label()
        mark.setPixmap(icon(symbol, accent).pixmap(18))
        self.name = label("", "note")
        heading.addWidget(mark)
        heading.addWidget(self.name, 1)
        box.addLayout(heading)
        self.value = label()
        self.value.setStyleSheet(f"font-size:20px; font-weight:700; color:{accent};")
        self.note = label("", "note")
        for line in (self.value, self.note):
            box.addWidget(line)
        for line in (self.name, self.value, self.note):
            line.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        self.full = ("", "", "")

    def display(self, heading, main, note):
        self.full = heading, main, note
        self.fit()

    def fit(self):
        for line, text in zip((self.name, self.value, self.note), self.full):
            line.setText(line.fontMetrics().elidedText(text, Qt.ElideRight, line.width()))
            line.setToolTip(text if line.text() != text else "")

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.fit()


class Records(QAbstractListModel):
    def __init__(self, parent):
        super().__init__(parent)
        self.rows = []
        self.ranks = []
        self.max_value = 0

    def replace(self, rows, values):
        self.beginResetModel()
        self.rows = rows
        self.max_value = values[0] if values else 0
        self.ranks = []
        for i in range(len(rows)):
            # Equal play times receive the same rank.
            tied = values and i and values[i] == values[i - 1]
            self.ranks.append(self.ranks[-1] if tied else i + 1)
        self.endResetModel()

    def rowCount(self, parent=QModelIndex()):
        return 0 if parent.isValid() else len(self.rows)

    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid():
            return None
        record = self.rows[index.row()]
        if role in (Qt.DisplayRole, Qt.AccessibleTextRole):
            return title(record) + " · " + record.game.system
        if role == Qt.ToolTipRole:
            return record.game.rom


class ActivityRow(QStyledItemDelegate):
    def __init__(self, page):
        super().__init__(page)
        self.page = page
        self.fallback = console(2, False)

    def sizeHint(self, option, index):
        return QSize(0, 72)

    def paint(self, painter, option, index):
        page = self.page
        t = page.manager.t
        i = index.row()
        rec = page.model.rows[i]
        game = rec.game
        rect = option.rect.adjusted(0, 1, -7, -5)
        active = option.state & (QStyle.State_MouseOver | QStyle.State_Selected)
        painter.save()
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.SmoothPixmapTransform)
        path = QPainterPath()
        path.addRoundedRect(rect.toRectF(), 9, 9)
        painter.fillPath(path, QColor("#302c48" if active else "#1b1f2d"))
        x, y, w = rect.x(), rect.y(), rect.width()
        def field(left, top, width, height):
            return QStyle.visualRect(option.direction, rect, QRect(left, top, width, height))

        line = Tiles.line
        rank = page.model.ranks[i]
        line(painter, field(x+5, y, 48, rect.height()), f"{rank:02}",
             LILAC if rank <= 3 else MUTED, 14, True, Qt.AlignHCenter)
        art = field(x+58, y+9, 74, 48)
        pix = None
        if game.cover and page.root:
            pix = page.grid.thumbnail(page.root / game.cover)
        pix = pix or self.fallback
        frame = QPainterPath()
        frame.addRoundedRect(art.toRectF(), 5, 5)
        painter.fillPath(frame, QColor("#292941"))
        painter.setClipPath(frame)
        target = QRect(0, 0, 0, 0)
        target.setSize(pix.size().scaled(art.size(), Qt.KeepAspectRatio))
        target.moveCenter(art.center())
        painter.drawPixmap(target, pix)
        painter.setClipping(False)
        sub = game.system
        accent = MINT
        if page.mode == "playtime":
            value = rec.seconds
            primary = duration(value)
            if rec.last_played:
                sub += "    ·    " + stamp(rec.last_played)
        elif page.mode == "recent":
            primary = stamp(rec.last_played) or t("undated")
            sub += "    ·    " + source_name(rec, t)
            accent = LILAC if rec.last_played else MUTED
        else:
            primary = stamp(rec.added)
            sub += "    ·    " + pretty_size(game.size)
            accent = LILAC
        with_bar = page.mode == "playtime"
        bar_width = min(250, w // 4) if with_bar else 0
        right = 128 if with_bar else 173
        text_width = w - 180 - right - bar_width
        line(painter, field(x+148, y+8, text_width, 25), title(rec), "#f1f3fd", 15, True)
        line(painter, field(x+148, y+33, text_width, 23), sub, MUTED, 12)
        if with_bar:
            left = x + w - bar_width - right - 20
            top = y + 29
            painter.fillRect(field(left, top, bar_width, 8), QColor("#33394f"))
            if value:
                fill = max(3, round(bar_width * value / page.model.max_value))
                painter.fillRect(field(left, top, fill, 8), QColor(accent))
        line(painter, field(x+w-right-18, y, right, rect.height()), primary,
             accent, 14, True, Qt.AlignRight)
        painter.restore()


class Dashboard(QWidget):
    def __init__(self, manager):
        super().__init__()
        self.manager = manager
        self.grid = manager.grid
        self.root: Path | None = None
        self.mode = "playtime"
        self.choose_initial_tab = True
        self.activity = Activity(())
        self.counts = {}
        self.local_error = False
        self.ordered = {k: [] for k in MODES}
        box = QVBoxLayout(self)
        box.setContentsMargins(32, 28, 32, 19)
        box.setSpacing(18)
        top = QHBoxLayout()
        self.heading = label("", "heading")
        top.addWidget(self.heading)
        top.addStretch()
        self.trends = button("", lambda: manager.tool("period"), symbol="clock")
        top.addWidget(self.trends)
        self.help = button("", self.explain, "link")
        top.addWidget(self.help)
        top.addSpacing(6)
        self.reload = button("", manager.refresh, symbol="refresh")
        self.reload.setFixedWidth(44)
        self.reload.setStyleSheet("padding:0;")
        top.addWidget(self.reload)
        box.addLayout(top)
        self.pages = QStackedWidget()
        box.addWidget(self.pages, 1)
        self.blank = QWidget()
        empty = QVBoxLayout(self.blank)
        empty.addStretch(4)
        art = label()
        art.setPixmap(console(4))
        self.status = label("", "section")
        self.select = button("", manager.select_card, "primary")
        for widget in (art, self.status, self.select):
            empty.addWidget(widget, 0, Qt.AlignHCenter)
        empty.addStretch(6)
        self.pages.addWidget(self.blank)
        self.body = QWidget()
        content = QVBoxLayout(self.body)
        content.setContentsMargins(0, 0, 0, 0)
        content.setSpacing(14)
        self.pages.addWidget(self.body)
        self.total = Summary("clock", MINT)
        self.top = Summary("trophy", GOLD)
        self.last = Summary("play", LILAC)
        stats = QHBoxLayout()
        stats.setSpacing(12)
        for section in (self.total, self.top, self.last):
            stats.addWidget(section, 1)
        content.addLayout(stats)
        self.tools = QBoxLayout(QBoxLayout.LeftToRight)
        self.tools.setSpacing(12)
        self.tab_row = QHBoxLayout()
        self.tab_row.setSpacing(6)
        self.tools.addLayout(self.tab_row)
        self.tabs = {}
        for mode in MODES:
            tab = button("", lambda checked=False, k=mode: self.switch(k))
            tab.setCheckable(True)
            tab.setStyleSheet("""
                QPushButton {padding:0 10px; color:#adb6cf; border:none; background:transparent;}
                QPushButton:hover {background:#22283a;}
                QPushButton:checked {background:#352e50; color:#d3c2ff;}""")
            self.tabs[mode] = tab
            self.tab_row.addWidget(tab)
        self.search = QLineEdit()
        self.search.addAction(icon("search"), QLineEdit.LeadingPosition)
        self.search.setClearButtonEnabled(True)
        self.search.setMinimumWidth(170)
        self.search.textChanged.connect(self.filter)
        self.tools.addWidget(self.search, 1)
        content.addLayout(self.tools)
        self.results = QStackedWidget()
        self.empty = label("", "muted", True)
        self.empty.setAlignment(Qt.AlignCenter)
        self.results.addWidget(self.empty)
        self.list = QListView(objectName="grid")
        self.model = Records(self)
        self.list.setModel(self.model)
        self.list.setItemDelegate(ActivityRow(self))
        self.list.setUniformItemSizes(True)
        self.list.setMouseTracking(True)
        self.list.viewport().setCursor(Qt.PointingHandCursor)
        self.list.setVerticalScrollMode(QListView.ScrollPerPixel)
        self.list.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.list.clicked.connect(self.open_record)
        self.list.activated.connect(self.open_record)
        self.grid.repaint_timer.timeout.connect(self.list.viewport().update)
        self.results.addWidget(self.list)
        content.addWidget(self.results, 1)
        foot = QHBoxLayout()
        self.hint = label("", "note", True)
        self.number = label("", "number")
        foot.addWidget(self.hint, 1)
        foot.addWidget(self.number)
        content.addLayout(foot)

    def open_record(self, index):
        if self.root and index.isValid() and self.root == self.manager.root:
            self.manager.open_entry(Entry(self.model.rows[index.row()].game, self.root))

    def explain(self):
        t, a = self.manager.t, self.activity
        panel = Panel(self.manager, t("sources"), 485)
        panel.body.addWidget(label(t("sources"), "section"))
        panel.body.addWidget(label(t("source_note"), "", True))
        if self.root:
            panel.body.addWidget(label(t("ignored", a=a.unmatched_logs, d=a.invalid_dates,
                                        s=a.skipped), "muted", True))
        panel.body.addWidget(button(t("close"), panel.accept, "primary"), 0, Qt.AlignRight)
        panel.exec()

    def load(self, root=None, activity=None, counts=None, local_error=False, *, reset=False):
        if reset:
            self.choose_initial_tab = True
            self.search.clear()
        self.root = root
        self.activity = activity or Activity(())
        self.local_error = local_error
        records = self.activity.records
        # Keep counts for the summary and details of currently installed games.
        counts = counts or {}
        self.counts = {r.game.rom: n for r in records if (n := counts.get(r.game.rom, 0)) > 0}
        self.ordered = {
            "playtime": sorted((r for r in records if r.seconds is not None),
                               key=lambda r: -r.seconds),
            "recent": sorted((r for r in records if r.recent_rank is not None),
                             key=lambda r: r.recent_rank),
            "added": sorted((r for r in records if r.added), key=lambda r: r.added, reverse=True),
        }
        if root and self.choose_initial_tab:
            self.mode = next((k for k in MODES if self.ordered[k]), "playtime")
            self.choose_initial_tab = False
        self.localize()

    def localize(self):
        m, t = self.manager, self.manager.t
        self.heading.setText(t("dashboard"))
        self.help.setText(t("sources"))
        self.trends.setText(t("period"))
        self.trends.setVisible(bool(self.root))
        self.reload.setToolTip(t("refresh") + "  (F5)")
        self.reload.setAccessibleName(t("refresh"))
        self.reload.setEnabled(not m.initial and not m.scan_busy)
        self.select.setText(t("select"))
        self.select.setVisible(not m.initial and not m.scan_busy)
        status = ("checking" if m.initial else "scanning" if m.scan_busy else
                  "multiple" if m.multiple else "connect")
        self.status.setText(t(status))
        self.pages.setCurrentWidget(self.body if self.root else self.blank)
        self.search.setPlaceholderText(t("search_activity"))
        for key, tab in self.tabs.items():
            tab.setText(t(key))
        timed = self.ordered["playtime"]
        self.total.display(t("recorded"), duration(sum(r.seconds for r in timed)) if timed else "—",
                           t("measured", n=len(timed)) if timed else t("missing_time"))
        high = max(self.counts.values(), default=0)
        leaders = [r for r in self.activity.records if self.counts.get(r.game.rom) == high]
        leader = title(leaders[0]) if len(leaders) == 1 else t("tied", n=len(leaders))
        self.top.display(t("most"), leader if leaders else "—",
                         t("at_least", n=high) if leaders else t("no_history"))
        self.top.setToolTip(t("launches_hint"))
        latest = next(iter(self.ordered["recent"]), None)
        self.last.display(t("last"), title(latest) if latest else "—",
                          (stamp(latest.last_played) or source_name(latest, t))
                          if latest else t("no_history"))
        self.switch(self.mode)
        self.layout_tools()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.layout_tools()

    def layout_tools(self):
        # Leave room for a usable search field with wide fonts and long translations.
        margins = self.layout().contentsMargins()
        available = self.width() - margins.left() - margins.right()
        tab_width = sum(tab.sizeHint().width() for tab in self.tabs.values())
        tab_width += self.tab_row.spacing() * (len(self.tabs) - 1)
        needed = tab_width + self.tools.spacing() + self.search.minimumWidth()
        self.tools.setDirection(QBoxLayout.TopToBottom if needed > available else QBoxLayout.LeftToRight)

    def switch(self, mode):
        self.mode = mode
        for key, tab in self.tabs.items():
            tab.setChecked(key == mode)
        t = self.manager.t
        hint = t(mode + "_hint")
        if self.local_error:
            hint = t("local_error") + " " + hint
        self.hint.setText(hint)
        self.filter()

    def filter(self):
        records = self.ordered[self.mode]
        text = self.search.text().strip().casefold()
        if text:
            records = [r for r in records if text in title(r).casefold() or text in r.game.rom.casefold()]
        values = [r.seconds for r in records] if self.mode == "playtime" else []
        self.model.replace(records, values)
        self.list.scrollToTop()
        self.number.setText(f"{len(records):,}")
        self.results.setCurrentWidget(self.list if records else self.empty)
        self.empty.setText(self.manager.t("empty" if text else "no_history"))
