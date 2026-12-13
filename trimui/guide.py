"""Offline guides to the handheld and the Windows app, with separate reading positions."""
from functools import partial
from html import escape
import re
from typing import NamedTuple
from unicodedata import normalize

from PySide6.QtCore import QPointF, QSignalBlocker, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QTextLayout, QTextOption
from PySide6.QtWidgets import (
    QButtonGroup, QFrame, QHBoxLayout, QLineEdit, QListWidget, QListWidgetItem, QScrollArea,
    QSizePolicy, QStackedWidget, QStyle, QStyledItemDelegate, QVBoxLayout, QWidget,
)

from . import manual
from .controls import Controls
from .design import INK, LILAC, button, console, icon, label
from .guide_images import StepImage, examples
from .reading import TextSize
from .translations import columns
from .i18n import LANGUAGES, translator
from .manual import manager

BOOKS = {"console": manual, "app": manager}


_TEXT = {
    "console": ("게임기", "Handheld", "掌机", "本体", "Consola"),
    "app": ("PC 앱", "PC app", "电脑应用", "PC アプリ", "Aplicación"),
    "setup": ("처음 시작하기", "Getting started", "入门", "はじめに", "Primeros pasos"),
    "tools": ("관리 도구", "Tools", "管理工具", "管理ツール", "Herramientas"),
    "explore": ("게임과 기록", "Games and activity", "游戏与记录", "ゲームと履歴", "Juegos y actividad"),
    "manage": ("게임 관리", "Manage games", "管理游戏", "ゲームの管理", "Gestionar juegos"),
    "save_files": ("저장 데이터", "Save files", "游戏存档", "セーブデータ", "Partidas guardadas"),
    "support": ("업데이트와 문제 해결", "Updates and support", "更新与故障排查", "更新とトラブル", "Actualizaciones y ayuda"),
    "basics": ("기본 조작", "Getting started", "基本操作", "基本操作", "Primeros pasos"),
    "storage": ("게임과 SD 카드", "Games and storage", "游戏和存储卡", "ゲームと SD カード", "Juegos y tarjeta SD"),
    "play": ("기종별 사용법", "Emulators", "模拟器使用", "機種別の使い方", "Emuladores"),
    "connect": ("무선 연결과 멀티플레이", "Connectivity", "连接与联机", "通信と接続", "Conexiones"),
    "help": ("시스템과 문제 해결", "System and support", "系统与故障排查", "システムとトラブル", "Sistema y ayuda"),
    "search_console": ("게임기 가이드 검색", "Search handheld guide", "搜索掌机指南", "本体ガイドを検索", "Buscar en esta guía"),
    "search_app": ("앱 가이드 검색", "Search app guide", "搜索应用指南", "アプリガイドを検索", "Buscar en esta guía"),
    "none": ("일치하는 주제가 없습니다", "No matching topics", "没有符合条件的主题", "該当する項目がありません", "No hay temas que coincidan"),
    "clear": ("검색 지우기", "Clear search", "清除搜索", "検索をクリア", "Borrar búsqueda"),
    "previous": ("이전", "Previous", "上一节", "前へ", "Anterior"),
    "next": ("다음", "Next", "下一节", "次へ", "Siguiente"),
    "press": ("그림의 버튼을 눌러 기능을 확인하세요.", "Select a button on the diagram to see what it does.",
              "点击图中的按键即可查看功能。", "図のボタンを押すと機能を確認できます。", "Pulsa un botón del dibujo para ver su función."),
    "tip": ("참고", "Note", "提示", "ヒント", "Consejo"),
    "example_screen": ("실행 화면 예시", "Sample screen", "示例界面", "画面例", "Pantalla de ejemplo"),
    "example_diagram": ("조작 예시", "Illustration", "操作示意图", "操作イメージ", "Ilustración"),
    "view_image": ("크게 보기", "Enlarge", "查看大图", "拡大表示", "Ampliar"),
    "zoom_in": ("확대", "Zoom in", "放大", "拡大", "Acercar"),
    "zoom_out": ("축소", "Zoom out", "缩小", "縮小", "Alejar"),
    "actual_size": ("원본 크기", "Actual size", "原始大小", "原寸大", "Tamaño real"),
    "fit_image": ("창에 맞춤", "Fit to window", "适应窗口", "全体表示", "Ajustar a la ventana"),
    "mark_control": ("강조 표시", "Highlight", "突出显示", "強調表示", "Resaltar"),
}

_TEXT = columns("guide", _TEXT)


_BUTTON = re.compile(r"(?<![A-Za-z0-9])(?:MENU|SELECT|START|POWER|L[12]|R[12]|FN|A|B|X|Y)(?![A-Za-z0-9])")


def _fold(value):
    return normalize("NFKC", value).casefold().replace("‑", "-").replace("‐", "-")


def _reading_line(style):
    line = label("", wrap=True)
    line.setTextFormat(Qt.RichText)
    line.setTextInteractionFlags(Qt.TextSelectableByMouse)
    line.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
    line.setStyleSheet("background:transparent;" + style)
    return line


class Bookmark(NamedTuple):
    topic: str
    query: str = ""
    scroll: int = 0
    contents_scroll: int = 0


class TopicLines(QStyledItemDelegate):
    """Use identical line wrapping for measurement and painting in the index."""

    def __init__(self, contents):
        super().__init__(contents)
        self.contents = contents
        self.step = 0

    def lines(self, index):
        heading = index.data(Qt.UserRole) is None
        font = self.contents.font()
        font.setPixelSize((14 if heading else 16) + self.step)
        font.setWeight(font.Weight.Bold if heading else font.Weight.Medium)
        text = QTextLayout(index.data(), font)
        option = QTextOption()
        option.setWrapMode(QTextOption.WrapAtWordBoundaryOrAnywhere)
        option.setTextDirection(self.contents.layoutDirection())
        option.setAlignment(Qt.AlignRight if self.contents.isRightToLeft() else Qt.AlignLeft)
        text.setTextOption(option)
        width = max(90, self.contents.viewport().width() - 28)
        text.beginLayout()
        y = 0
        while (line := text.createLine()).isValid():
            line.setLineWidth(width)
            line.setPosition(QPointF(0, y))
            y += line.height()
        text.endLayout()
        return text, y, heading

    def sizeHint(self, option, index):
        _, height, heading = self.lines(index)
        return QSize(0, int(height) + (23 if heading else 20))

    def paint(self, painter, option, index):
        text, height, heading = self.lines(index)
        selected = bool(option.state & QStyle.State_Selected)
        painter.save()
        painter.setRenderHint(painter.RenderHint.Antialiasing)
        rect = option.rect
        if not heading and (selected or option.state & QStyle.State_MouseOver):
            painter.setPen(Qt.NoPen)
            painter.setBrush(QColor("#c4afff" if selected else "#303852"))
            painter.drawRoundedRect(rect.adjusted(2, 1, -2, -1), 7, 7)
        painter.setPen(QColor("#77efd2" if heading else INK if selected else "#edf0fd"))
        y = rect.top() + (rect.height() - height) / 2 + (4 if heading else 0)
        text.draw(painter, QPointF(rect.left() + 14, y))
        painter.restore()


class Guide(QWidget):
    open_screen = Signal(str)

    def __init__(self, lang):
        super().__init__()
        self.book = "console"
        self.bookmarks = {key: Bookmark(book.ORDER[0]) for key, book in BOOKS.items()}
        self.current = self.bookmarks[self.book].topic
        self.matches = []
        outer = QVBoxLayout(self)
        outer.setContentsMargins(24, 20, 24, 18)
        outer.setSpacing(16)
        top = QHBoxLayout()
        top.setSpacing(12)
        self.heading = label("", "heading")
        top.addWidget(self.heading)
        switch = QFrame(objectName="switch")
        switch.setStyleSheet("""
            QFrame#switch {background:#1d2335; border:1px solid #48516c; border-radius:10px;}
            QPushButton {min-height:36px; padding:0 10px; border-radius:7px;
                         font-size:16px; color:#edf1ff; background:transparent; border:1px solid transparent;}
            QPushButton:hover {background:#282d44;}
            QPushButton:checked {background:#c4afff; color:#171426;}
            QPushButton:focus {border-color:#ffffff;}""")
        modes = QHBoxLayout(switch)
        modes.setContentsMargins(4, 4, 4, 4)
        modes.setSpacing(3)
        self.tabs = {}
        self.group = QButtonGroup(self)
        for key in BOOKS:
            tab = button("", partial(self.switch_book, key))
            tab.setCheckable(True)
            tab.setIconSize(QSize(20, 20))
            self.group.addButton(tab)
            modes.addWidget(tab)
            self.tabs[key] = tab
        self.tabs["console"].setToolTip("TRIMUI Smart Pro · TG5040")
        self.tabs["app"].setToolTip("TRIMUI Smart Pro Manager · Windows")
        top.addWidget(switch)
        top.addStretch()
        self.zoom = TextSize(self)
        top.addWidget(self.zoom)
        outer.addLayout(top)
        body = QHBoxLayout()
        body.setSpacing(16)
        outer.addLayout(body, 1)
        self.index_panel = QWidget()
        index_layout = QVBoxLayout(self.index_panel)
        index_layout.setContentsMargins(0, 0, 0, 0)
        index_layout.setSpacing(5)
        body.addWidget(self.index_panel)
        self.search = QLineEdit()
        self.search.setStyleSheet("font-size:15px; placeholder-text-color:#c6cee4; padding:0 6px;")
        self.search.setClearButtonEnabled(True)
        self.search.setMaxLength(120)
        self.search.addAction(icon("search"), QLineEdit.LeadingPosition)
        self.search.textChanged.connect(self.filter)
        index_layout.addWidget(self.search)
        self.contents = QListWidget()
        self.contents.setResizeMode(QListWidget.Adjust)
        self.topic_lines = TopicLines(self.contents)
        self.contents.setItemDelegate(self.topic_lines)
        self.contents.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.contents.setVerticalScrollMode(QListWidget.ScrollPerPixel)
        self.contents.setCursor(Qt.PointingHandCursor)
        self.contents.setStyleSheet("""
            QListWidget {background:transparent; border:none; padding:0; outline:0;}
            QScrollBar::handle:vertical {background:#66718d;}""")
        self.contents.currentItemChanged.connect(self._selected)
        index_layout.addWidget(self.contents, 1)
        self.pages = QStackedWidget()
        body.addWidget(self.pages, 1)
        self.blank = QWidget()
        blank = QVBoxLayout(self.blank)
        blank.addStretch()
        mark = label()
        mark.setPixmap(console(3))
        self.empty = label("", "section", True)
        self.empty.setAlignment(Qt.AlignCenter)
        self.reset = button("", self.search.clear, "primary")
        for item in (mark, self.empty, self.reset):
            blank.addWidget(item, 0, Qt.AlignCenter)
        blank.addStretch()
        self.pages.addWidget(self.blank)
        self.page = QFrame(objectName="paper")
        self.page.setStyleSheet("""
            QFrame#paper {background:#1c2131; border-radius:12px; border:1px solid #424a64;}
            QScrollArea, QWidget#article {background:transparent;}""")
        self.pages.addWidget(self.page)
        layout = QVBoxLayout(self.page)
        layout.setContentsMargins(0, 8, 0, 8)
        layout.setSpacing(2)
        self.scroll = QScrollArea()
        self.scroll.setFrameShape(QFrame.NoFrame)
        self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        layout.addWidget(self.scroll, 1)
        article = QWidget(objectName="article")
        self.article = article
        self.flow = QVBoxLayout(article)
        self.flow.setContentsMargins(18, 12, 18, 18)
        self.flow.setSpacing(15)
        self.title = _reading_line("font-weight:700; color:#ffffff;")
        self.intro = _reading_line("color:#e2e8fc;")
        self.flow.addWidget(self.title)
        self.flow.addWidget(self.intro)
        rule = QFrame()
        rule.setFixedHeight(1)
        rule.setStyleSheet("background:#414b64;")
        self.flow.addWidget(rule)
        self.instruction = label("", "badge", True)
        self.flow.addWidget(self.instruction)
        self.controls = Controls()
        self.controls.setMaximumWidth(455)
        self.flow.addWidget(self.controls, 0, Qt.AlignHCenter)
        self.steps = []
        self.images = []
        most = max(len(version[2]) for book in BOOKS.values()
                   for languages in book.TOPICS.values() for version in languages.values())
        for i in range(most):
            step = QWidget()
            step.setStyleSheet("background:transparent;")
            row = QHBoxLayout(step)
            row.setContentsMargins(0, 4, 0, 0)
            row.setSpacing(12)
            number = label(f"{i + 1:02}")
            number.setStyleSheet("background:#c4afff;color:#1a1035;font-size:15px;"
                                 "font-weight:bold;border-radius:7px;")
            number.setFixedSize(34, 29)
            number.setAlignment(Qt.AlignCenter)
            row.addWidget(number, 0, Qt.AlignTop)
            lines = QVBoxLayout()
            lines.setSpacing(7)
            name = _reading_line("font-weight:700;color:#ffffff;")
            content = _reading_line("color:#e5eafa;")
            lines.addWidget(name)
            lines.addWidget(content)
            preview = StepImage(self.t)
            self.images.append(preview)
            lines.addWidget(preview)
            row.addLayout(lines, 1)
            self.flow.addWidget(step)
            self.steps.append((step, name, content))
        self.tip = _reading_line("color:#dbfff5;background:#193b40;"
                                 "padding:13px;border-radius:8px;")
        self.flow.addWidget(self.tip)
        self.jump = button("", self._jump)
        self.jump.setIconSize(QSize(18, 18))
        self.jump.setStyleSheet("""
            QPushButton {color:#d8caff; background:#302945; border-color:#4e4369;}
            QPushButton:hover, QPushButton:focus {background:#403458; border-color:#ae94ff;}""")
        self.flow.addWidget(self.jump, 0, Qt.AlignLeft)
        self.flow.addStretch()
        self.scroll.setWidget(article)
        footer = QHBoxLayout()
        footer.setContentsMargins(18, 3, 18, 0)
        self.previous = button("", lambda: self.move_topic(-1))
        self.next = button("", lambda: self.move_topic(1))
        self.position = label()
        self.position.setStyleSheet("font-size:15px; font-weight:600; color:#d4dafa;")
        for btn in (self.previous, self.next):
            btn.setStyleSheet("""
                QPushButton {background:#2e344c; color:#f0eaff; border-color:#525b77; font-size:15px;}
                QPushButton:hover, QPushButton:focus {background:#484268; border-color:#cebaff;}
                QPushButton:disabled {background:transparent; color:#959fbc; border-color:transparent;}
            """)
        footer.addWidget(self.previous)
        footer.addStretch()
        footer.addWidget(self.position)
        footer.addStretch()
        footer.addWidget(self.next)
        layout.addLayout(footer)
        sizes = [(self.title, 25), (self.intro, 17), (self.tip, 16), (self.instruction, 16)]
        for _, name, content in self.steps:
            sizes.extend(((name, 19), (content, 17)))
        self.text_lines = [(line, base, line.styleSheet()) for line, base in sizes]
        self.zoom.changed.connect(self._text_size)
        self._text_size(0)
        self.set_language(lang)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.index_panel.setFixedWidth(max(206, min(287, round(self.width() * .26))))

    def _text_size(self, step):
        self.topic_lines.step = step
        self.contents.doItemsLayout()
        if item := self.contents.currentItem():
            self.contents.scrollToItem(item)
        for line, base, style in self.text_lines:
            line.setStyleSheet(f"{style}font-size:{base + 2*step}px;")
        self.flow.invalidate()
        self.article.updateGeometry()

    def t(self, key):
        return _TEXT[key][self.column]

    @property
    def book_data(self):
        return BOOKS[self.book]

    def _jump(self):
        if self.book == "app":
            self.open_screen.emit(manager.DESTINATIONS[self.current])

    def set_language(self, lang):
        self.lang = lang if lang in LANGUAGES else "ko"
        self.setLayoutDirection(Qt.RightToLeft if self.lang == "ar" else Qt.LeftToRight)
        self.position.setLayoutDirection(Qt.LeftToRight)
        self.column = tuple(LANGUAGES).index(self.lang)
        self.heading.setText(translator(self.lang)("guide"))
        self.zoom.localize(self.lang)
        for key, tab in self.tabs.items():
            tab.setText(" " + self.t(key))
            tab.setAccessibleName(self.t(key))
        self.empty.setText(self.t("none"))
        self.reset.setText(self.t("clear"))
        self.previous.setText("‹  " + self.t("previous"))
        self.next.setText(self.t("next") + "  ›")
        self.instruction.setText(self.t("press"))
        self.controls.set_language(self.lang)
        # A query in one language should not hide the translated topic.
        self.bookmarks = {key: Bookmark(mark.topic) for key, mark in self.bookmarks.items()}
        self._load(Bookmark(self.current))

    def switch_book(self, key, *, topic=None):
        if key == self.book and not topic:
            return
        self.bookmarks[self.book] = Bookmark(
            self.current, self.search.text(), self.scroll.verticalScrollBar().value(),
            self.contents.verticalScrollBar().value(),
        )
        self.book = key
        if topic:
            self.bookmarks[key] = Bookmark(topic)
        self._load(self.bookmarks[key])

    def _load(self, bookmark):
        self.current = bookmark.topic
        for key, tab in self.tabs.items():
            tab.setChecked(key == self.book)
            tab.setIcon(icon(key, INK if key == self.book else "#d7dff7"))
        prompt = self.t("search_" + self.book)
        self.search.setPlaceholderText(translator(self.lang)("topic_search"))
        self.search.setToolTip(prompt + "   Ctrl+F")
        self.search.setAccessibleName(prompt)
        self.contents.setAccessibleName(self.heading.text() + " · " + self.t(self.book))
        self.index = {}
        for key in self.book_data.ORDER:
            title, intro, steps, tip = self.book_data.TOPICS[key][self.lang]
            words = [title, intro, *(part for step in steps for part in step), tip]
            self.index[key] = _fold(" ".join(words))
        with QSignalBlocker(self.search):
            self.search.setText(bookmark.query)
        self.filter()
        if bookmark.scroll or bookmark.contents_scroll:
            # Qt recalculates the text height on the next layout pass.
            QTimer.singleShot(0, self, partial(self._restore_scroll, bookmark))

    def _restore_scroll(self, bookmark):
        if (self.current == bookmark.topic and self.search.text() == bookmark.query
                and self.bookmarks[self.book] is bookmark):
            self.scroll.verticalScrollBar().setValue(bookmark.scroll)
            self.contents.verticalScrollBar().setValue(bookmark.contents_scroll)

    def filter(self):
        query = _fold(self.search.text().strip())
        self.matches = [k for k in self.book_data.ORDER if all(word in self.index[k] for word in query.split())]
        self.pages.setCurrentWidget(self.page if self.matches else self.blank)
        if self.matches and self.current not in self.matches:
            self.current = self.matches[0]
        with QSignalBlocker(self.contents):
            self.contents.clear()
            for section, items in self.book_data.GROUPS:
                visible = [k for k in items if k in self.matches]
                if not visible:
                    continue
                section_item = QListWidgetItem(self.t(section))
                section_item.setFlags(Qt.NoItemFlags)
                self.contents.addItem(section_item)
                for key in visible:
                    title = self.book_data.TOPICS[key][self.lang][0]
                    item = QListWidgetItem(title)
                    item.setData(Qt.UserRole, key)
                    item.setToolTip(title)
                    self.contents.addItem(item)
                    if key == self.current:
                        self.contents.setCurrentItem(item)
        if self.matches:
            self.contents.scrollToItem(self.contents.currentItem())
            self.render_topic()

    def _selected(self, item):
        if item and item.data(Qt.UserRole):
            self.current = item.data(Qt.UserRole)
            self.render_topic()

    def select_topic(self, key):
        if key not in self.matches:
            return
        for row in range(self.contents.count()):
            if self.contents.item(row).data(Qt.UserRole) == key:
                self.contents.setCurrentRow(row)
                break

    def move_topic(self, amount):
        if self.current in self.matches:
            target = self.matches.index(self.current) + amount
            if 0 <= target < len(self.matches):
                self.select_topic(self.matches[target])

    def images_ready(self):
        expected = examples(self.book, self.lang, self.current)
        loaded = {i: image.example for i, image in enumerate(self.images, 1)
                  if not image.isHidden() and not image.pixmap.isNull()}
        return bool(expected) and loaded == expected

    def render_topic(self):
        title, intro, steps, tip = self.book_data.TOPICS[self.current][self.lang]
        words = self.search.text().split()
        pattern = re.compile("|".join(map(re.escape, words)), re.IGNORECASE) if words else None

        def marked(text):
            def plain(chunk):
                if self.book == "app":
                    return escape(chunk)
                return _BUTTON.sub(lambda m: '<b style="color:#dbcaff">' + m[0] + '</b>', escape(chunk))

            if not pattern:
                return plain(text)
            chunks, start = [], 0
            for match in pattern.finditer(text):
                chunks.append(plain(text[start:match.start()]))
                chunks.append('<span style="background-color:#765a27;color:#ffedbb;">'
                              + escape(match[0]) + '</span>')
                start = match.end()
            return "".join(chunks) + plain(text[start:])

        self.title.setText(marked(title))
        def paragraph(text):
            return f'<div style="line-height:125%">{marked(text)}</div>'

        self.intro.setText(paragraph(intro))
        self.controls.setVisible(self.current == "keys")
        self.instruction.setVisible(self.current == "keys")
        samples = examples(self.book, self.lang, self.current)
        for i, (step, name, content) in enumerate(self.steps):
            step.setVisible(i < len(steps))
            self.images[i].set_example(samples.get(i + 1), steps[i][0] if i < len(steps) else "")
            if i < len(steps):
                name.setText(marked(steps[i][0]))
                content.setText(paragraph(steps[i][1]))
        self.tip.setText(f'<b style="color:#75edca">{self.t("tip")}</b>　{marked(tip)}')
        if self.isRightToLeft():
            # An initial "USB" or "RetroArch" should not change the direction
            # of the entire Arabic paragraph.
            lines = [self.title, self.intro, self.tip]
            for _, head, body in self.steps[:len(steps)]:
                lines.extend((head, body))
            for line in lines:
                line.setText(f'<div dir="rtl" align="right">{line.text()}</div>')
        self.jump.setVisible(self.book == "app")
        if self.book == "app":
            target = manager.DESTINATIONS[self.current]
            from .library_text import language
            action = language(self.lang)({"update": "upd_title", "backups": "pc_library"}.get(target, target))
            self.jump.setText(" " + action + "   ›")
            self.jump.setAccessibleName(action)
            self.jump.setIcon(icon(target, LILAC))
        index = self.matches.index(self.current)
        self.position.setText(f"{index + 1:02}   /   {len(self.matches):02}")
        self.previous.setEnabled(index > 0)
        self.next.setEnabled(index + 1 < len(self.matches))
        self.flow.invalidate()
        self.article.updateGeometry()
        self.scroll.verticalScrollBar().setValue(0)
