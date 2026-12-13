"""The console handbook is part of the app and needs no card or online services."""
from html import escape
import re
from unicodedata import normalize

from PySide6.QtCore import QSignalBlocker, QSize, Qt
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLineEdit, QListWidget, QListWidgetItem, QScrollArea,
    QSizePolicy, QStackedWidget, QVBoxLayout, QWidget,
)

from .controls import Controls
from .design import button, console, icon, label
from .i18n import LANGUAGES, translator
from .manual import GROUPS, ORDER, TOPICS


_TEXT = {
    "basics": ("기본 조작", "Getting started", "基本操作", "基本操作", "Primeros pasos"),
    "storage": ("게임과 SD 카드", "Games and storage", "游戏和存储卡", "ゲームと SD カード", "Juegos y tarjeta SD"),
    "play": ("기종별 사용법", "Emulators", "模拟器使用", "機種別の使い方", "Emuladores"),
    "connect": ("무선 연결과 멀티플레이", "Connectivity", "连接与联机", "通信と接続", "Conexiones"),
    "help": ("시스템과 문제 해결", "System and support", "系统与故障排查", "システムとトラブル", "Sistema y ayuda"),
    "search": ("가이드 검색", "Search the guide", "搜索指南", "ガイドを検索", "Buscar en la guía"),
    "none": ("일치하는 주제가 없습니다", "No matching topics", "没有符合条件的主题", "該当する項目がありません", "No hay temas que coincidan"),
    "clear": ("검색 지우기", "Clear search", "清除搜索", "検索をクリア", "Borrar búsqueda"),
    "previous": ("이전", "Previous", "上一节", "前へ", "Anterior"),
    "next": ("다음", "Next", "下一节", "次へ", "Siguiente"),
    "press": ("그림의 버튼을 눌러 기능을 확인하세요.", "Select a button on the diagram to see what it does.",
              "点击图中的按键即可查看功能。", "図のボタンを押すと機能を確認できます。", "Pulsa un botón del dibujo para ver su función."),
    "tip": ("참고", "Note", "提示", "ヒント", "Consejo"),
}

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


class Guide(QWidget):
    def __init__(self, lang):
        super().__init__()
        self.current = ORDER[0]
        self.matches = []
        outer = QVBoxLayout(self)
        outer.setContentsMargins(30, 27, 30, 20)
        outer.setSpacing(18)
        top = QHBoxLayout()
        top.setSpacing(12)
        self.heading = label("", "heading")
        top.addWidget(self.heading)
        self.model = label("SMART PRO  ·  TG5040", "number")
        top.addWidget(self.model)
        top.addStretch()
        self.search = QLineEdit()
        self.search.setMinimumWidth(195)
        self.search.setMaximumWidth(315)
        self.search.setClearButtonEnabled(True)
        self.search.setMaxLength(120)
        self.search.addAction(icon("search"), QLineEdit.LeadingPosition)
        self.search.textChanged.connect(self.filter)
        top.addWidget(self.search, 1)
        outer.addLayout(top)
        body = QHBoxLayout()
        body.setSpacing(16)
        outer.addLayout(body, 1)
        self.contents = QListWidget()
        self.contents.setFixedWidth(207)
        self.contents.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.contents.setVerticalScrollMode(QListWidget.ScrollPerPixel)
        self.contents.setCursor(Qt.PointingHandCursor)
        self.contents.setStyleSheet("""
            QListWidget {background:transparent; border:none; padding:0; outline:0;}
            QListWidget::item {padding:0 9px; border-radius:7px; color:#c2c9df;}
            QListWidget::item:disabled {color:#999fbb;}
            QListWidget::item:hover:enabled {background:#24283a;}
            QListWidget::item:selected {background:#393053; color:#e1d6ff;}
            QListWidget::item:focus {border:1px solid #9479d1;}""")
        self.contents.currentItemChanged.connect(self._selected)
        body.addWidget(self.contents)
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
            QFrame#paper {background:#1b1f2d; border-radius:12px; border:1px solid #31364a;}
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
        self.flow.setContentsMargins(22, 11, 14, 15)
        self.flow.setSpacing(12)
        self.title = _reading_line("font-size:22px; font-weight:700; color:#f6f4ff;")
        self.intro = _reading_line("font-size:15px; color:#c6cbe0;")
        self.flow.addWidget(self.title)
        self.flow.addWidget(self.intro)
        self.instruction = label("", "badge", True)
        self.flow.addWidget(self.instruction)
        self.controls = Controls()
        self.controls.setMaximumWidth(455)
        self.flow.addWidget(self.controls, 0, Qt.AlignHCenter)
        self.steps = []
        most = max(len(version[2]) for languages in TOPICS.values() for version in languages.values())
        for i in range(most):
            step = QWidget()
            step.setStyleSheet("background:transparent;")
            row = QHBoxLayout(step)
            row.setContentsMargins(0, 4, 0, 0)
            row.setSpacing(12)
            number = label(f"{i + 1:02}")
            number.setStyleSheet("background:#352f50;color:#cebbff;font-size:13px;"
                                 "font-weight:bold;border-radius:6px;")
            number.setFixedSize(30, 25)
            number.setAlignment(Qt.AlignCenter)
            row.addWidget(number, 0, Qt.AlignTop)
            lines = QVBoxLayout()
            lines.setSpacing(5)
            name = _reading_line("font-size:16px;font-weight:650;color:#f3f4fe;")
            content = _reading_line("font-size:15px;color:#c7cee3;")
            lines.addWidget(name)
            lines.addWidget(content)
            row.addLayout(lines, 1)
            self.flow.addWidget(step)
            self.steps.append((step, name, content))
        self.tip = _reading_line("font-size:14px;color:#b4dfd7;background:#1a3135;"
                                 "padding:12px;border-radius:8px;")
        self.flow.addWidget(self.tip)
        self.flow.addStretch()
        self.scroll.setWidget(article)
        footer = QHBoxLayout()
        footer.setContentsMargins(18, 3, 18, 0)
        self.previous = button("", lambda: self.move_topic(-1), "link")
        self.next = button("", lambda: self.move_topic(1), "link")
        self.position = label("", "note")
        for btn in (self.previous, self.next):
            btn.setStyleSheet("QPushButton:disabled {background:transparent; color:#727e98;}")
        footer.addWidget(self.previous)
        footer.addStretch()
        footer.addWidget(self.position)
        footer.addStretch()
        footer.addWidget(self.next)
        layout.addLayout(footer)
        self.set_language(lang)

    def t(self, key):
        return _TEXT[key][self.column]

    def set_language(self, lang):
        self.lang = lang if lang in LANGUAGES else "ko"
        self.column = tuple(LANGUAGES).index(self.lang)
        self.heading.setText(translator(self.lang)("guide"))
        self.search.setPlaceholderText(self.t("search"))
        self.search.setAccessibleName(self.t("search"))
        self.contents.setAccessibleName(self.heading.text())
        self.empty.setText(self.t("none"))
        self.reset.setText(self.t("clear"))
        self.previous.setText("‹  " + self.t("previous"))
        self.next.setText(self.t("next") + "  ›")
        self.instruction.setText(self.t("press"))
        self.controls.set_language(self.lang)
        self.index = {}
        for key in ORDER:
            title, intro, steps, tip = TOPICS[key][self.lang]
            words = [title, intro, *(part for step in steps for part in step), tip]
            self.index[key] = _fold(" ".join(words))
        with QSignalBlocker(self.search):
            self.search.clear()
        self.filter()

    def filter(self):
        query = _fold(self.search.text().strip())
        self.matches = [k for k in ORDER if all(word in self.index[k] for word in query.split())]
        self.pages.setCurrentWidget(self.page if self.matches else self.blank)
        if self.matches and self.current not in self.matches:
            self.current = self.matches[0]
        with QSignalBlocker(self.contents):
            self.contents.clear()
            for section, items in GROUPS:
                visible = [k for k in items if k in self.matches]
                if not visible:
                    continue
                section_item = QListWidgetItem(self.t(section))
                section_item.setFlags(Qt.NoItemFlags)
                section_item.setSizeHint(QSize(0, 32))
                font = section_item.font()
                font.setPixelSize(13)
                font.setBold(True)
                section_item.setFont(font)
                self.contents.addItem(section_item)
                for key in visible:
                    title = TOPICS[key][self.lang][0]
                    item = QListWidgetItem(title)
                    item.setData(Qt.UserRole, key)
                    item.setSizeHint(QSize(0, 37))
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

    def render_topic(self):
        title, intro, steps, tip = TOPICS[self.current][self.lang]
        words = self.search.text().split()
        pattern = re.compile("|".join(map(re.escape, words)), re.IGNORECASE) if words else None

        def marked(text):
            def plain(chunk):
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
        self.intro.setText(marked(intro))
        self.controls.setVisible(self.current == "keys")
        self.instruction.setVisible(self.current == "keys")
        for i, (step, name, content) in enumerate(self.steps):
            step.setVisible(i < len(steps))
            if i < len(steps):
                name.setText(marked(steps[i][0]))
                content.setText(marked(steps[i][1]))
        self.tip.setText(f'<b style="color:#75edca">{self.t("tip")}</b>　{marked(tip)}')
        index = self.matches.index(self.current)
        self.position.setText(f"{index + 1:02}   /   {len(self.matches):02}")
        self.previous.setEnabled(index > 0)
        self.next.setEnabled(index + 1 < len(self.matches))
        self.flow.invalidate()
        self.article.updateGeometry()
        self.scroll.verticalScrollBar().setValue(0)
