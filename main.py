"""Launch the TRIMUI Smart Pro Manager desktop app."""
import os
import sys
from threading import Thread

from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QFontDatabase, QIcon
from PySide6.QtWidgets import QApplication

from trimui import __version__
from trimui.design import STYLES, console
from trimui.guide import BOOKS, Guide
from trimui.i18n import LANGUAGES
from trimui.update_install import startup_session
from trimui.window import Manager


def certificates():
    """Use the root certificates that ship with macOS in the app bundle.

    The bundled OpenSSL otherwise looks where the build machine's Python
    keeps them, which does not exist on other Macs.
    """
    if sys.platform == "darwin" and getattr(sys, "frozen", False):
        os.environ.setdefault("SSL_CERT_FILE", "/etc/ssl/cert.pem")


def application():
    app = QApplication.instance() or QApplication(sys.argv)
    if app.property("trimuiReady"):
        return app
    app.setOrganizationName("TRIMUIManager")
    app.setApplicationName("TRIMUI Smart Pro Manager")
    app.setApplicationVersion(__version__)
    app.setStyle("Fusion")
    font = QFont()
    if sys.platform == "darwin":
        # Core Text supplies the system font and its CJK, Thai and Arabic fallbacks.
        font.setFamilies([QFontDatabase.systemFont(QFontDatabase.GeneralFont).family()])
    else:
        font.setFamilies(["Segoe UI", "Malgun Gothic", "Yu Gothic UI", "Microsoft YaHei UI", "sans-serif"])
    app.setFont(font)
    app.setStyleSheet(STYLES)
    app.setWindowIcon(QIcon(console(5, False).copy(65, 0, 250, 180)))
    app.setProperty("trimuiReady", True)
    return app


def run():
    certificates()
    app = application()
    if "--check-network" in sys.argv:
        from trimui.network import check_services
        return check_services()
    if "--check-bundle" in sys.argv:
        # Exercise the same TLS initialization as urllib without any requests.
        import ssl
        try:
            context = ssl.create_default_context()
            if not context.check_hostname or context.verify_mode != ssl.CERT_REQUIRED:
                return 2
            # Windows reads its certificate store. On macOS, require loaded roots.
            if sys.platform == "darwin" and not context.get_ca_certs():
                return 2
        except OSError:
            return 2
        # Also import the optional transport and its native crypto libraries
        # from the one-file bundle without starting a network connection.
        import paramiko
        import zeroconf
        from trimui import artwork, device, storage, wifi, inspector, game_lists, exchange
        if not all((paramiko.SFTPClient, artwork.ArtworkDialog, device.DeviceDialog,
                    storage.StorageDialog, wifi.WifiDialog, zeroconf.Zeroconf, inspector.InspectorDialog,
                    game_lists.GameLists, exchange.Exchange)):
            return 1
        # Exercise every packaged locale, including the interactive controls.
        reader = Guide("ko")
        reader.setAttribute(Qt.WA_DontShowOnScreen)
        reader.resize(920, 700)
        reader.show()
        for lang in LANGUAGES:
            reader.set_language(lang)
            for name, book in BOOKS.items():
                reader.switch_book(name)
                for topic in book.ORDER:
                    reader.select_topic(topic)
                    if reader.current != topic or not reader.title.text() or not reader.images_ready():
                        return 1
                reader.select_topic("keys" if name == "console" else "workspace")
                app.processEvents()
                if (reader.controls.isVisible() != (name == "console")
                        or reader.jump.isVisible() != (name == "app") or reader.grab().isNull()):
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
