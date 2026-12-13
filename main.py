"""Launch the TRIMUI Smart Pro Manager desktop app."""
import sys
from threading import Thread

from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QIcon
from PySide6.QtWidgets import QApplication

from trimui import __version__
from trimui.design import STYLES, console
from trimui.guide import Guide
from trimui.i18n import LANGUAGES
from trimui.manual import ORDER
from trimui.update_install import startup_session
from trimui.window import Manager


def application():
    app = QApplication.instance() or QApplication(sys.argv)
    app.setOrganizationName("TRIMUIManager")
    app.setApplicationName("TRIMUI Smart Pro Manager")
    app.setApplicationVersion(__version__)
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
        # Exercise every packaged locale, including the interactive controls.
        reader = Guide("ko")
        reader.setAttribute(Qt.WA_DontShowOnScreen)
        reader.resize(920, 700)
        reader.show()
        for lang in LANGUAGES:
            reader.set_language(lang)
            for topic in ORDER:
                reader.select_topic(topic)
                if reader.current != topic or not reader.title.text():
                    return 1
            reader.select_topic("keys")
            app.processEvents()
            if not reader.controls.isVisible() or reader.grab().isNull():
                return 1
        reader.close()
        return 0
    restart = startup_session()
    window = Manager()
    window.show()
    if restart:
        app.processEvents()
        restart.acknowledge()
        Thread(target=restart.clean, daemon=True).start()
    window.updates.startup(restarted=bool(restart))
    return app.exec()


if __name__ == "__main__":
    sys.exit(run())
