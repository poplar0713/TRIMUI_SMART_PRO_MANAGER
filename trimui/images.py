"""Decode cover images with the same size limits in previews and the library."""
from PySide6.QtCore import Qt
from PySide6.QtGui import QImageReader


def read_image(path):
    reader = QImageReader(str(path))
    reader.setAutoTransform(True)
    size = reader.size()
    if not size.isValid() or size.width() * size.height() > 32_000_000:
        return None
    if size.width() > 540 or size.height() > 400:
        reader.setScaledSize(size.scaled(540, 400, Qt.KeepAspectRatio))
    img = reader.read()
    return None if img.isNull() else img
