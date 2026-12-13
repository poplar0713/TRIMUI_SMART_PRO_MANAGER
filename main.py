"""Launch the TRIMUI Smart Pro Manager desktop app."""
from pathlib import Path
import sys

from PySide6.QtGui import QFont, QIcon
from PySide6.QtWidgets import QApplication

from trimui.design import STYLES, console
from trimui.guide import Guide
from trimui.window import Manager


def application():
    app = QApplication.instance() or QApplication(sys.argv)
    app.setOrganizationName("TRIMUIManager")
    app.setApplicationName("TRIMUI Smart Pro Manager")
    app.setStyle("Fusion")
    font = QFont()
    font.setFamilies(["Segoe UI", "Malgun Gothic", "Yu Gothic UI", "Microsoft YaHei UI", "sans-serif"])
    app.setFont(font)
    app.setStyleSheet(STYLES)
    app.setWindowIcon(QIcon(console(5, False).copy(65, 0, 250, 180)))
    return app


def run():
    app = application()
    if "--check-bundle" in sys.argv:
        # Exercise the packaged Qt plugins, Korean file paths and native PDF renderer.
        reader = Guide("ko")
        bundled = Path(__file__).resolve().parent / "assets" / "guide-ko.pdf"
        if not reader.load(bundled):
            return 1
        reader.resize(920, 680)
        reader.set_fit("page")
        reader.page.setValue(reader.page.maximum())
        return int(reader.error is not None or reader.canvas.pixmap().isNull())
    window = Manager()
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(run())
