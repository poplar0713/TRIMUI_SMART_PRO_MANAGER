"""Read a local guide in the manager, including when the device is offline."""

import sys
from contextlib import closing
from pathlib import Path

import pypdfium2 as pdf
from PySide6.QtCore import QSettings, Qt, QTimer
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import (
    QFileDialog, QFrame, QHBoxLayout, QLabel, QMessageBox, QPushButton,
    QScrollArea, QSizePolicy, QSpinBox, QVBoxLayout, QWidget,
)


_TEXT = {
    "ko": (
        "사용 가이드", "PDF 열기", "이전 페이지", "다음 페이지", "페이지",
        "축소", "확대", "폭 맞춤", "한 페이지", "한국어 원문",
        "PDF 열기를 눌러 가이드를 선택하세요.", "이 PDF를 열 수 없습니다.",
        "이 페이지를 표시할 수 없습니다.",
    ),
    "en": (
        "User guide", "Open PDF", "Previous page", "Next page", "Page",
        "Zoom out", "Zoom in", "Fit width", "Fit page", "Original in Korean",
        "Select Open PDF to choose a guide.", "This PDF could not be opened.",
        "This page could not be displayed.",
    ),
    "zh": (
        "使用指南", "打开 PDF", "上一页", "下一页", "页码",
        "缩小", "放大", "适合宽度", "整页显示", "韩文原版",
        "请点击“打开 PDF”选择指南。", "无法打开此 PDF。", "无法显示此页。",
    ),
    "ja": (
        "使い方ガイド", "PDF を開く", "前のページ", "次のページ", "ページ",
        "縮小", "拡大", "幅に合わせる", "全体を表示", "韓国語版",
        "「PDF を開く」からガイドを選んでください。", "この PDF を開けません。",
        "このページを表示できません。",
    ),
    "es": (
        "Guía de uso", "Abrir PDF", "Página anterior", "Página siguiente", "Página",
        "Alejar", "Acercar", "Ajustar al ancho", "Ver página", "Original en coreano",
        "Pulsa «Abrir PDF» para elegir una guía.", "No se pudo abrir el PDF.",
        "No se pudo mostrar esta página.",
    ),
}

_DOWNLOAD = "TRIMUI_SMART_PRO_한국어_사용_가이드.pdf"
_ERRORS = (OSError, ValueError, OverflowError, pdf.PdfiumError)


def guide_paths():
    """Prefer a PDF chosen by the user, then a bundled or downloaded copy."""
    saved = QSettings().value("guide/path")
    if isinstance(saved, str) and saved:
        yield Path(saved)
    yield Path(sys.executable).parent / "assets" / "guide-ko.pdf"
    yield Path(__file__).resolve().parents[1] / "assets" / "guide-ko.pdf"
    yield Path.home() / "Downloads" / _DOWNLOAD


class Guide(QWidget):
    def __init__(self, lang: str, parent=None):
        super().__init__(parent)
        self.document = None
        self.path = None
        self.scale = 1.0
        self.fit = "width"
        self.error = None
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 24)
        layout.setSpacing(16)
        header = QHBoxLayout()
        self.heading = QLabel(objectName="heading")
        self.source = QLabel(objectName="muted")
        self.source.setTextFormat(Qt.TextFormat.PlainText)
        self.source.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        self.open_button = QPushButton(objectName="primary")
        self.open_button.clicked.connect(self.choose)
        header.addWidget(self.heading)
        header.addSpacing(6)
        header.addWidget(self.source, 1)
        header.addWidget(self.open_button)
        layout.addLayout(header)

        self.controls = QWidget()
        bar = QHBoxLayout(self.controls)
        bar.setContentsMargins(0, 0, 0, 0)
        bar.setSpacing(6)
        self.page = QSpinBox()
        self.page.setButtonSymbols(QSpinBox.ButtonSymbols.NoButtons)
        self.page.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.page.setKeyboardTracking(False)
        self.page.valueChanged.connect(self.page_changed)
        self.count = QLabel(objectName="muted")
        self.percent = QLabel()
        self.percent.setMinimumWidth(48)
        self.percent.setAlignment(Qt.AlignmentFlag.AlignCenter)

        def button(symbol, callback):
            control = QPushButton(symbol)
            if symbol:
                control.setFixedWidth(36)
                control.setStyleSheet("padding: 0; min-height: 36px; font-size: 19px;")
            control.clicked.connect(callback)
            bar.addWidget(control)
            return control

        self.previous = button("‹", self.page.stepDown)
        bar.addWidget(self.page)
        bar.addWidget(self.count)
        self.next = button("›", self.page.stepUp)
        bar.addStretch()
        self.smaller = button("−", lambda: self.zoom(0.8))
        bar.addWidget(self.percent)
        self.larger = button("+", lambda: self.zoom(1.25))
        self.width_button = button("", lambda: self.set_fit("width"))
        self.page_button = button("", lambda: self.set_fit("page"))
        layout.addWidget(self.controls)

        self.canvas = QLabel()
        self.scroll = QScrollArea()
        self.scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.scroll.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.scroll.setWidget(self.canvas)
        self.scroll.viewport().setStyleSheet("background-color: #0b0d15;")
        layout.addWidget(self.scroll, 1)
        self.resize_timer = QTimer(self, singleShot=True, interval=75)
        self.resize_timer.timeout.connect(self.render)
        self.set_language(lang)
        for path in guide_paths():
            if path.is_file() and self.load(path):
                break
        self.controls.setVisible(bool(self.document))

    def set_language(self, lang: str):
        t = _TEXT.get(lang, _TEXT["en"])
        self.heading.setText(t[0])
        self.open_button.setText(t[1])
        for control, text in zip(
            (self.previous, self.next, self.page, self.smaller, self.larger), t[2:7]
        ):
            control.setAccessibleName(text)
            control.setToolTip(text)
        self.width_button.setText(t[7])
        self.page_button.setText(t[8])
        self.text = t
        self.update_source()
        if not self.document or self.error:
            self.message(self.error or 10)

    def update_source(self):
        if self.path:
            name = self.path.name
            self.source.setText(self.text[9] if name in ("guide-ko.pdf", _DOWNLOAD) else name)
            self.source.setToolTip(str(self.path))

    def message(self, index):
        self.error = index
        self.canvas.setText(self.text[index])
        self.canvas.adjustSize()

    def choose(self):
        path, _ = QFileDialog.getOpenFileName(self, self.text[1], "", "PDF (*.pdf)")
        if path:
            if self.load(Path(path)):
                QSettings().setValue("guide/path", path)
            else:
                QMessageBox.warning(self, self.text[0], self.text[11])

    def load(self, path: Path) -> bool:
        try:
            doc = pdf.PdfDocument(path)
            if not len(doc):
                doc.close()
                return False
        except _ERRORS:
            return False
        if self.document:
            self.document.close()
        self.document = doc
        self.path = path
        self.update_source()
        self.controls.show()
        self.count.setText(f"/ {len(doc)}")
        self.page.blockSignals(True)
        self.page.setRange(1, len(doc))
        self.page.setValue(1)
        self.page.blockSignals(False)
        self.fit = "width"
        self.page_changed()
        return True

    def page_changed(self):
        self.previous.setEnabled(self.page.value() > 1)
        self.next.setEnabled(self.page.value() < self.page.maximum())
        self.render()
        self.scroll.verticalScrollBar().setValue(0)
        self.scroll.horizontalScrollBar().setValue(0)

    def zoom(self, factor):
        self.fit = None
        self.scale = max(0.25, min(5.0, self.scale * factor))
        self.render()

    def set_fit(self, mode):
        self.fit = mode
        self.render()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if self.fit and self.document:
            self.resize_timer.start()

    def render(self):
        if not self.document:
            return
        try:
            with closing(self.document[self.page.value() - 1]) as page:
                w, h = page.get_size()
                if w <= 0 or h <= 0:
                    raise ValueError
                if self.fit:
                    space = self.scroll.maximumViewportSize()
                    self.scale = max(1, space.width() - 24) / w
                    if self.fit == "page":
                        self.scale = min(self.scale, max(1, space.height() - 4) / h)
                # Bound bitmap memory even when a custom PDF has oversized pages.
                ratio = self.devicePixelRatioF()
                self.scale = min(self.scale, 4096 / (max(w, h) * ratio))
                with closing(page.render(scale=self.scale * ratio, rev_byteorder=True)) as bmp:
                    image = QImage(bmp.buffer, bmp.width, bmp.height, bmp.stride,
                                   QImage.Format.Format_RGB888)
                    # The buffer belongs to PDFium and expires when the bitmap closes.
                    pixmap = QPixmap.fromImage(image.copy())
                    pixmap.setDevicePixelRatio(ratio)
        except _ERRORS:
            self.message(12)
            return
        self.error = None
        self.canvas.setPixmap(pixmap)
        self.canvas.adjustSize()
        self.percent.setText(f"{self.scale:.0%}")
        self.larger.setEnabled(self.scale < 5.0)
        self.smaller.setEnabled(self.scale > 0.25)
