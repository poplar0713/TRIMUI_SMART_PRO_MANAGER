"""Text size controls shared by the tools and both offline guides."""
from PySide6.QtCore import Signal, Qt
from PySide6.QtGui import QShortcut
from PySide6.QtWidgets import QHBoxLayout, QWidget

from .design import button
from .i18n import translator


class TextSize(QWidget):
    changed = Signal(int)

    def __init__(self, page):
        super().__init__(page)
        self.size_step = 0
        self.setLayoutDirection(Qt.LeftToRight)
        row = QHBoxLayout(self)
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(4)
        self.smaller = button("A−", self.decrease)
        self.larger = button("A+", self.increase)
        for btn, size in ((self.smaller, 15), (self.larger, 19)):
            btn.setStyleSheet(f"QPushButton {{font-size:{size}px; padding:0; color:#eeeaff;}}"
                              "QPushButton:disabled {color:#929bb6;}")
            btn.setFixedSize(46, 42)
            row.addWidget(btn)
        for key, slot in (("Ctrl+-", self.decrease), ("Ctrl+=", self.increase),
                          ("Ctrl++", self.increase)):
            shortcut = QShortcut(key, page)
            shortcut.setContext(Qt.WidgetWithChildrenShortcut)
            shortcut.activated.connect(slot)

    def localize(self, lang):
        t = translator(lang)
        for btn, key, shortcut in ((self.smaller, "text_smaller", "Ctrl+−"),
                                   (self.larger, "text_larger", "Ctrl++")):
            btn.setAccessibleName(t(key))
            btn.setToolTip(t(key) + "   " + shortcut)

    def decrease(self):
        self.set_step(self.size_step - 1)

    def increase(self):
        self.set_step(self.size_step + 1)

    def set_step(self, value):
        value = max(-1, min(2, value))
        if self.size_step != value:
            self.size_step = value
            self.smaller.setEnabled(value > -1)
            self.larger.setEnabled(value < 2)
            self.changed.emit(value)
