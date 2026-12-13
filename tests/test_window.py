"""Navigate the actual widgets with an isolated vault and a disposable SD card."""
import os
from pathlib import Path
from string import Formatter
from tempfile import TemporaryDirectory
import time
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QEventLoop, QSettings, Qt, QTimer
from PySide6.QtWidgets import QApplication, QPushButton

from main import application
from trimui import dialogs
from trimui.i18n import LANGUAGES, TEXT
from trimui.window import Manager


def spin_until(condition, timeout=5):
    deadline = time.monotonic() + timeout
    while not condition():
        if time.monotonic() > deadline:
            raise AssertionError("Timed out waiting for UI background task")
        loop = QEventLoop()
        QTimer.singleShot(15, loop.quit)
        loop.exec()


class ManagerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = application()

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        pc = Path(tmp.name)
        self.root = pc / "card"
        self.vault = pc / "vault"
        self.rom = self.root / "Roms/GBA/Sunrise.gba"
        self.save = self.root / "RetroArch/.retroarch/saves/Sunrise.srm"
        for path in (self.rom.parent, self.save.parent, self.root / "Emus", self.root / "Roms/GB"):
            path.mkdir(parents=True)
        (self.root / "Roms/GB/Snow.gb").write_bytes(b"snow")
        self.rom.write_bytes(b"sunrise")
        self.save.write_bytes(b"save")
        config = QSettings(str(pc / "settings.ini"), QSettings.IniFormat)
        config.setValue("vault", str(self.vault))
        self.enterContext(patch("trimui.window.QSettings", return_value=config))
        self.enterContext(patch("trimui.window.activity_directory", return_value=pc / "activity"))
        self.drives = self.enterContext(patch("trimui.library.discover", return_value=[]))
        self.message = self.enterContext(patch("trimui.window.message"))
        self.window = Manager()
        self.window.setAttribute(Qt.WA_DontShowOnScreen)
        self.window.show()
        self.window.timer.stop()
        self.addCleanup(self.window.close)
        self.idle()

    def idle(self):
        w = self.window
        spin_until(lambda: not (w.initial or w.poll_busy or w.scan_busy or w.vault_busy or w.progress))

    def connect_card(self):
        self.drives.return_value = [self.root]
        self.window.reload.click()
        self.idle()
        self.assertEqual(self.window.root, self.root)
        self.assertEqual(len(self.window.games), 2)

    def test_discovery_search_filter_language_and_disconnect(self):
        w = self.window
        self.assertEqual(w.headline.text(), w.t("connect"))
        self.connect_card()
        self.assertTrue(w.space.isVisible())
        self.assertEqual(w.count.text(), "2")
        w.search.setText("SunRIse")
        self.assertEqual(w.count.text(), "1")
        w.system.setCurrentText("GB")
        self.assertEqual(w.headline.text(), w.t("empty"))
        w.prompt.click()
        self.assertEqual(w.count.text(), "2")
        for i, lang in enumerate(LANGUAGES):
            w.languages.setCurrentIndex(i)
            self.assertEqual(w.heading.text(), TEXT["games"][i])
            self.assertEqual(w.lang, lang)
        self.drives.return_value = []
        w.poll()
        self.idle()
        self.assertFalse(w.space.isVisible())
        self.assertFalse(w.action.isVisible())
        self.assertEqual(w.grid.entries.rowCount(), 0)
        self.assertFalse(self.message.called)

    def test_dashboard_connection_ranking_and_refresh(self):
        w = self.window
        w.nav["dashboard"].click()
        page = w.dashboard
        self.assertTrue(page.blank.isVisible())
        self.assertEqual(page.status.text(), w.t("connect"))
        (self.root / "Roms/recentlist.json").write_text(
            '[{"rompath":"Roms/GB/Snow.gb"},{"rompath":"Roms/GBA/Sunrise.gba"}]')
        log = self.root / "RetroArch/.retroarch/playlists/logs/GBA/Sunrise.lrtl"
        log.parent.mkdir(parents=True)
        log.write_text('{"runtime":"1:02:03","last_played":"1970-02-01 03:00:00"}')
        self.connect_card()
        self.assertTrue(page.body.isVisible())
        self.assertEqual(page.total.full[1], "01:02:03")
        self.assertEqual(page.last.full[1:], ("Snow", w.t("stock")))
        self.assertEqual(page.top.full[1], w.t("tied", n=2))
        self.assertEqual(page.activity.invalid_dates, 1)
        self.assertEqual(page.model.rowCount(), 1)
        page.tabs["launches"].click()
        self.assertEqual(page.model.ranks, [1, 1])
        page.tabs["recent"].click()
        self.assertEqual([r.game.title for r in page.model.rows], ["Snow", "Sunrise"])
        page.search.setText("RISE")
        self.assertEqual(page.model.rowCount(), 1)
        with patch.object(w, "open_entry") as opened:
            page.list.clicked.emit(page.model.index(0))
            self.assertEqual(opened.call_args.args[0].game.title, "Sunrise")
        initial = page.counts.copy()
        page.reload.click()
        self.idle()
        self.assertEqual(page.search.text(), "RISE")
        self.assertEqual(page.counts, initial)
        self.assertEqual(page.mode, "recent")
        page.search.clear()
        log.write_text('{"runtime":"1:12:03"}')
        w.refresh()
        self.idle()
        self.assertEqual(page.top.full[1:], ("Sunrise", w.t("at_least", n=2)))
        page.tabs["added"].click()
        if os.name == "nt":
            self.assertEqual(page.model.rowCount(), 2)
        for i in range(len(LANGUAGES)):
            w.languages.setCurrentIndex(i)
            self.assertEqual(page.heading.text(), TEXT["dashboard"][i])
            self.assertEqual(page.tabs["added"].text(), TEXT["added"][i])
        self.drives.return_value = []
        w.poll()
        self.idle()
        self.assertTrue(page.blank.isVisible())
        self.assertEqual(page.model.rowCount(), 0)
        self.assertFalse(page.counts)
        self.connect_card()
        self.assertEqual(page.top.full[1:], ("Sunrise", w.t("at_least", n=2)))
        self.assertFalse(self.message.called)

    def test_dashboard_without_writable_pc_storage_or_runtime(self):
        w = self.window
        (self.root / "Roms/recentlist.json").write_text('{"rompath":"Roms/GB/Snow.gb"}')
        with patch("trimui.window.observations.observe", side_effect=PermissionError()):
            self.connect_card()
        w.nav["dashboard"].click()
        page = w.dashboard
        self.assertEqual(page.mode, "recent")
        self.assertEqual(page.total.full[1], "—")
        self.assertEqual(page.model.rows[0].game.title, "Snow")
        page.tabs["playtime"].click()
        self.assertTrue(page.empty.isVisible())
        page.tabs["launches"].click()
        self.assertIn(w.t("local_error"), page.hint.text())
        self.assertEqual(page.counts, {"Roms/GB/Snow.gb": 1})
        self.assertFalse(self.message.called)

    def test_archive_then_restore_from_grid(self):
        self.connect_card()
        w = self.window
        w.search.setText("Sunrise")

        def choose(key, accept=True):
            # Operate the real modal dialogs without touching desktop input.
            pressed = []

            def click():
                modal = QApplication.activeModalWidget()
                if isinstance(modal, dialogs.Details):
                    QTimer.singleShot(20, click)
                elif not accept:
                    modal.reject()
                    return
                for btn in modal.findChildren(QPushButton):
                    if btn.text() == w.t(key):
                        pressed.append(key)
                        btn.click()
                        return
                modal.reject()

            QTimer.singleShot(20, click)
            w.grid.clicked.emit(w.grid.entries.index(0))
            self.idle()
            self.assertEqual(len(pressed), 2 if accept else 1)

        choose("archive", accept=False)
        self.assertTrue(self.rom.exists())
        self.assertFalse(self.vault.exists())
        choose("archive")
        self.assertFalse(self.rom.exists())
        self.assertFalse(self.save.exists())
        self.assertEqual(len(w.copies), 1)
        self.assertEqual(self.message.call_args.args[1], w.t("success"))
        w.nav["backups"].click()
        self.idle()
        choose("restore")
        self.assertEqual(self.rom.read_bytes(), b"sunrise")
        self.assertEqual(self.save.read_bytes(), b"save")
        w.nav["games"].click()
        self.assertEqual(w.grid.entries.rowCount(), 2)

    def test_install_via_file_selection(self):
        self.connect_card()
        w = self.window
        path = self.root.parent / "별빛.gba"
        path.write_bytes(b"new")
        selected = []

        def select_game():
            dialog = QApplication.activeModalWidget()
            dialog.system.setCurrentText("GBA")
            btn = next(b for b in dialog.findChildren(QPushButton) if b.text() == w.t("browse"))
            btn.click()
            selected.append(dialog.rom.text())
            dialog.commit.click()

        with patch("trimui.dialogs.QFileDialog.getOpenFileName", return_value=(str(path), "")):
            QTimer.singleShot(20, select_game)
            w.action.click()
        self.idle()
        self.assertEqual(selected, [str(path)])
        self.assertEqual((self.rom.parent / path.name).read_bytes(), b"new")
        self.assertEqual(w.count.text(), "3")

    def test_translated_templates(self):
        for key, strings in TEXT.items():
            self.assertEqual(len(strings), len(LANGUAGES), key)
            fields = [{f for _, f, _, _ in Formatter().parse(s) if f} for s in strings]
            self.assertTrue(all(f == fields[0] for f in fields), key)
