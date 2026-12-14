"""Navigate the actual widgets with an isolated vault and a disposable SD card."""
import json
import os
from dataclasses import replace
from datetime import datetime
from pathlib import Path
from string import Formatter
from tempfile import TemporaryDirectory
import time
import unittest
from unittest.mock import Mock, patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QEventLoop, QSettings, Qt, QTimer
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QLabel, QPushButton

from main import application
from trimui import __version__, dialogs
from trimui.emulator_browser import EmulatorInfo
from trimui.i18n import LANGUAGES, TEXT
from trimui.platforms import describe
from trimui.releases import Release, ReleaseError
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

    def test_update_check_is_optional_and_does_not_install(self):
        w = self.window
        u = w.updates
        self.assertIn(__version__, u.button.text())
        future = Release("v8.0.0", 120, "a" * 64)
        with patch("trimui.updates.update_install.packaged", return_value=True), patch(
            "trimui.updates.releases.fetch_latest", return_value=future
        ) as fetch, patch("trimui.updates.update_install.prepare") as prepare:
            u.button.click()
            dialog = u.dialog
            self.assertTrue(dialog.auto.isChecked())
            dialog.auto.click()
            self.assertFalse(w.settings.value("updates/auto", type=bool))
            u.automatic_check()
            fetch.assert_not_called()
            dialog.check.click()
            spin_until(lambda: u.state == "available")
            self.assertTrue(dialog.install.isVisible())
            self.assertIn(future.tag, u.button.text())
            prepare.assert_not_called()
            dialog.dismiss.click()
            self.assertIsNone(u.dialog)
            u.button.click()
            u.dialog.auto.click()
            u.dialog.reject()
            self.assertTrue(w.settings.value("updates/auto", type=bool))
            prepare.assert_not_called()

    def test_automatic_update_check_offline_retry_and_source_build(self):
        w, u = self.window, self.window.updates
        with patch("trimui.updates.releases.fetch_latest", side_effect=ReleaseError("network")):
            u.automatic_check()
            spin_until(lambda: u.state == "network")
            self.assertIsNone(u.dialog)
        future = Release("v8.0.0", 120, "a" * 64)
        with patch("trimui.updates.releases.fetch_latest", return_value=future):
            u.button.click()
            self.assertEqual(u.dialog.status.text(), w.t("upd_network"))
            u.dialog.check.click()
            spin_until(lambda: u.state == "available")
            self.assertTrue(u.dialog.install.isHidden())
            self.assertEqual(u.dialog.caption.text(), w.t("upd_source"))
            u.dialog.reject()
        w.progress = object()
        try:
            u.checked(True, future, None)
            self.assertIsNone(u.dialog)
        finally:
            w.progress = None
        u.checked(False, Release("v" + __version__, 123, "b" * 64), None)
        self.assertEqual(u.state, "latest")

    def test_macos_app_checks_on_startup_and_asks_for_a_new_disk_image(self):
        w, u = self.window, self.window.updates
        future = Release("v8.0.0", 120, "a" * 64)
        with patch("trimui.updates.update_install.mac_app", return_value=True), patch(
            "trimui.updates.releases.fetch_latest", return_value=future
        ), patch("trimui.updates.update_install.prepare") as prepare:
            with patch.object(QTimer, "singleShot") as later:
                u.startup()
            later.assert_called_once_with(1000, u.automatic_check)
            u.button.click()
            u.dialog.check.click()
            spin_until(lambda: u.state == "available")
            self.assertTrue(u.dialog.install.isHidden())
            self.assertEqual(u.dialog.caption.text(), w.t("upd_mac"))
            u.begin()
            prepare.assert_not_called()
            u.dialog.reject()

    def test_update_cancellation_exclusion_and_restart(self):
        w, u = self.window, self.window.updates
        future = Release("v8.0.0", 120, "a" * 64)
        with patch("trimui.updates.update_install.packaged", return_value=True), patch(
            "trimui.updates.submit"
        ) as submit:
            u.checked(False, future, None)
            u.button.click()
            dialog = u.dialog
            w.progress = object()
            try:
                u.begin()
                submit.assert_not_called()
            finally:
                w.progress = None
            dialog.install.click()
            self.assertTrue(u.busy)
            self.assertFalse(w.close())
            w.start(self.root, (), Mock())
            self.assertFalse(w.progress)
            u.progress(40, 120)
            self.assertEqual(dialog.bar.value(), 333)
            dialog.dismiss.click()
            self.assertTrue(u.cancel.is_set())
            package = Mock()
            u.prepared(package, None)
            package.discard.assert_called_once()
            self.assertEqual(u.state, "available")
            dialog.install.click()
            u.progress(120, 120)
            self.assertEqual(u.state, "verifying")
            u.prepared(None, ReleaseError("invalid"))
            self.assertEqual(u.state, "invalid")
            self.assertTrue(dialog.check.isEnabled())
            u.checked(False, future, None)
            dialog.install.click()
            u.prepared(package, None)
            self.assertFalse(dialog.dismiss.isEnabled())
            self.assertEqual(u.state, "installing")
            self.assertFalse(w.closed)
            u.installed(None, None)
            self.assertTrue(w.closed)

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

    def test_handbook_offline_and_across_navigation_and_languages(self):
        w = self.window
        self.assertIsNone(w.root)
        w.nav["guide"].click()
        g = w.guide
        self.assertTrue(g.isVisible())
        g.search.setText("MENU")
        w.focus_search()
        self.assertEqual(g.search.selectedText(), "MENU")
        g.select_topic("saves")
        w.languages.setCurrentIndex(w.languages.findData("en"))
        self.assertEqual(g.current, "saves")
        self.assertEqual(g.heading.text(), "User guide")
        self.assertEqual(g.search.text(), "")
        w.nav["games"].click()
        self.connect_card()
        w.nav["guide"].click()
        self.assertEqual(g.current, "saves")
        self.drives.return_value = []
        w.poll()
        self.idle()
        self.assertIsNone(w.root)
        self.assertTrue(g.isVisible())
        self.assertFalse(self.message.called)

    def test_arabic_and_portuguese_keep_library_and_reading_position(self):
        w = self.window
        self.connect_card()
        self.addCleanup(QApplication.setLayoutDirection, self.app.layoutDirection())
        w.languages.setCurrentIndex(w.languages.findData("ar"))
        self.assertEqual(w.settings.value("language"), "ar")
        self.assertTrue(w.grid.isRightToLeft())
        self.assertFalse(w.device.isRightToLeft())
        self.assertFalse(w.path.isRightToLeft())
        w.nav["guide"].click()
        g = w.guide
        self.assertTrue(g.isRightToLeft())
        self.assertFalse(g.controls.isRightToLeft())
        g.switch_book("app", topic="wifi_transfer")
        topic = g.book_data.TOPICS["wifi_transfer"]
        g.search.setText(topic["ar"][0])
        self.assertIn("wifi_transfer", g.matches)
        w.languages.setCurrentIndex(w.languages.findData("pt"))
        self.assertEqual(w.settings.value("language"), "pt")
        self.assertFalse(g.isRightToLeft())
        self.assertEqual(g.search.text(), "")
        self.assertEqual(g.current, "wifi_transfer")
        self.assertIn(topic["pt"][0], g.title.text())
        w.nav["games"].click()
        self.assertFalse(w.grid.isRightToLeft())
        self.assertEqual(w.grid.entries.rowCount(), 2)

    def test_guide_and_tools_share_text_size_without_losing_place(self):
        w = self.window
        w.navigate("toolbox")
        tools = w.toolbox
        self.assertFalse(tools.tiles["storage"][0].isEnabled())
        self.assertTrue(tools.tiles["device_info"][0].isEnabled())
        self.assertTrue(tools.tiles["wireless"][0].isEnabled())
        title = tools.tiles["storage"][1]
        original = title.font().pixelSize()
        tools.zoom.larger.click()
        self.assertGreater(title.font().pixelSize(), original)
        w.navigate("guide")
        guide = w.guide
        self.assertEqual(guide.zoom.size_step, 1)
        guide.switch_book("app", topic="free_space")
        start = guide.intro.font().pixelSize()
        guide.zoom.larger.click()
        self.assertFalse(guide.zoom.larger.isEnabled())
        self.assertEqual(guide.current, "free_space")
        self.assertGreater(guide.intro.font().pixelSize(), start)
        self.assertEqual(w.settings.value("reading/size", type=int), 2)
        self.assertEqual(tools.zoom.size_step, 2)
        self.connect_card()
        w.navigate("toolbox")
        self.assertTrue(tools.tiles["storage"][0].isEnabled())
        for _ in range(3):
            tools.zoom.smaller.click()
        self.assertFalse(tools.zoom.smaller.isEnabled())
        self.assertLess(title.font().pixelSize(), original)
        self.assertEqual(guide.zoom.size_step, -1)

    def test_tool_text_fits_at_minimum_window_size(self):
        w = self.window
        self.addCleanup(QApplication.setLayoutDirection, self.app.layoutDirection())
        w.resize(920, 560)
        w.navigate("toolbox")
        tools = w.toolbox
        for i, lang in enumerate(LANGUAGES):
            w.languages.setCurrentIndex(i)
            for step in (2, 0):
                tools.zoom.set_step(step)
                for _ in range(3):
                    self.app.processEvents()
                self.assertEqual(tools.scroll.horizontalScrollBar().maximum(), 0)
                for name, (tile, title, desc) in tools.tiles.items():
                    with self.subTest(lang=lang, step=step, tool=name):
                        for line in (title, desc):
                            size = line.fontMetrics().boundingRect(
                                0, 0, line.width(), 0, Qt.TextWordWrap, line.text())
                            self.assertLessEqual(size.width(), line.width() + 1)
                            self.assertLessEqual(size.height(), line.height() + 1)
                            self.assertTrue(tile.rect().contains(line.geometry()))

    def test_app_guide_shortcuts_never_start_a_transfer_or_install(self):
        w = self.window
        with patch.object(w, "start") as start, patch.object(w.updates, "begin") as install:
            w.context_help()
            g = w.guide
            self.assertEqual((w.page, g.book, g.current), ("guide", "app", "connect_card"))
            g.search.setText("no-matches")
            w.focus_search()
            self.assertEqual(g.search.selectedText(), "no-matches")
            self.connect_card()
            for key, topic in (("games", "find_game"), ("dashboard", "history"),
                               ("emulators", "by_emulator"), ("backups", "library_folders")):
                w.nav[key].click()
                w.context_help()
                self.assertEqual(g.current, topic)
                self.assertEqual(g.search.text(), "")
                self.assertEqual(g.book, "app")
                self.assertTrue(g.isVisible())
            for topic, key in (("add_game", "games"), ("by_emulator", "emulators"),
                               ("history", "dashboard"), ("restore_saves", "backups")):
                g.select_topic(topic)
                g.jump.click()
                self.assertEqual(w.page, key)
                w.nav["guide"].click()
                self.assertEqual(g.current, topic)
            with patch.object(w, "exchange") as compare:
                g.select_topic("sync_games")
                g.jump.click()
                compare.assert_called_once_with()
                self.assertEqual(w.page, "guide")
            g.select_topic("app_update")
            g.jump.click()
            self.assertIsNotNone(w.updates.dialog)
            w.updates.dialog.reject()
            self.assertEqual(g.current, "app_update")
            self.assertEqual(w.page, "guide")
            start.assert_not_called()
            install.assert_not_called()

    def test_emulator_browser_filters_launchers_and_opens_info(self):
        w, b = self.window, self.window.browser
        w.nav["emulators"].click()
        self.assertTrue(b.blank.isVisible())
        for code in ("GB", "GBA", "NDS"):
            directory = self.root / "Emus" / code
            directory.mkdir()
            (self.root / "Roms" / code).mkdir(exist_ok=True)
            engine = "DraStic" if code == "NDS" else "mGBA"
            options = [{"name": engine, "launch": "launch.sh"}]
            if code == "GBA":
                options.append({"name": "gPSP", "launch": "other.sh"})
            (directory / "config.json").write_text(json.dumps({
                "launch": "launch.sh", "launchlist": options}))
        self.connect_card()
        self.assertEqual(len(b.tiles), 2)
        first = b.tiles[0]
        self.assertEqual(b.title(first.key), "mGBA")
        self.assertEqual(b.groups[first.key], ("GB", "GBA"))
        self.assertGreaterEqual(first.height(), 120)
        details = []

        def read_dialog():
            dialog = QApplication.activeModalWidget()
            if isinstance(dialog, EmulatorInfo):
                details.extend(line.text() for line in dialog.findChildren(QLabel))
            if dialog:
                dialog.reject()

        QTimer.singleShot(20, read_dialog)
        QTest.mouseClick(first.info, Qt.LeftButton)
        self.assertIn(describe("GBA", w.lang)[1], details)
        self.assertIn("gPSP", details)
        self.assertIn("Roms/GB/", details)
        self.assertEqual(w.page, "emulators")
        QTest.mouseClick(first, Qt.LeftButton)
        self.assertTrue(w.back.isVisible())
        self.assertEqual(w.grid.entries.rowCount(), 2)
        w.system.setCurrentText("GBA")
        self.assertEqual(w.grid.entries.rowCount(), 1)
        self.assertEqual(w.grid.entries.items[0].game.title, "Sunrise")
        details.clear()
        QTimer.singleShot(20, read_dialog)
        w.info.click()
        self.assertIn("Roms/GBA/", details)
        self.assertNotIn("Roms/GB/", details)
        w.refresh()
        self.idle()
        self.assertEqual(w.system.currentData(), "GBA")
        self.assertEqual(w.grid.entries.rowCount(), 1)
        w.back.click()
        b.tabs["by_system"].click()
        self.assertEqual(len(b.tiles), 3)
        b.search.setText("gBa")
        self.assertEqual(len(b.tiles), 2)  # mGBA is also the default for GB.
        b.search.setText("Game Boy Advance")
        self.assertEqual(len(b.tiles), 1)
        b.tiles[0].click()
        self.assertEqual(w.grid.entries.rowCount(), 1)
        self.assertEqual(w.system.currentData(), "GBA")
        self.assertFalse(w.system.isVisible())
        w.nav["games"].click()
        self.assertEqual(w.grid.entries.rowCount(), 2)
        self.assertFalse(w.back.isVisible())
        self.assertFalse(self.message.called)

    def test_collection_does_not_offer_an_unrelated_install_folder(self):
        target = self.root / "Best/Highlights/Roms"
        target.mkdir(parents=True)
        (target / "Coast.gb").write_bytes(b"sun")
        self.drives.return_value = [self.root]
        self.window.refresh()
        self.idle()
        w = self.window
        w.system.setCurrentText("BEST")
        self.assertEqual(w.grid.entries.rowCount(), 1)
        self.assertFalse(w.action.isVisible())
        self.assertTrue(w.info.isVisible())
        w.nav["emulators"].click()
        next(tile for tile in w.browser.tiles if "BEST" in w.browser.groups[tile.key]).click()
        self.assertFalse(w.action.isVisible())
        self.assertEqual(w.grid.entries.rowCount(), 1)
        self.drives.return_value = []
        w.poll()
        self.idle()
        self.assertEqual(w.grid.entries.rowCount(), 0)
        self.assertTrue(w.browser.blank.isVisible())

    def test_empty_emulator_install_target_and_disconnect(self):
        w, b = self.window, self.window.browser
        (self.root / "Roms/PSP").mkdir()
        self.connect_card()
        w.nav["emulators"].click()
        b.search.setText("nothing here")
        self.assertTrue(b.blank.isVisible())
        b.prompt.click()
        self.assertEqual(len(b.tiles), 3)
        b.search.setText("PSP")
        for i in range(len(LANGUAGES)):
            w.languages.setCurrentIndex(i)
            self.assertEqual(b.heading.text(), w.t("emulators"))
            self.assertEqual(len(b.tiles), 1)
        b.tiles[0].click()
        self.assertEqual(w.headline.text(), w.t("emu_no_games"))
        self.assertTrue(w.info.isVisible())
        choices = []

        def check_add():
            dialog = QApplication.activeModalWidget()
            choices.append((dialog.system.currentText(), dialog.system.count()))
            dialog.reject()

        QTimer.singleShot(20, check_add)
        w.prompt.click()
        self.assertEqual(choices, [("PSP", 1)])
        self.drives.return_value = []
        w.poll()
        self.idle()
        self.assertTrue(b.blank.isVisible())
        self.assertEqual(b.status.text(), w.t("connect"))
        self.assertFalse(b.groups)
        self.assertFalse(w.group)
        self.assertEqual(b.search.text(), "")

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
        self.assertEqual(tuple(page.tabs), ("playtime", "recent", "added"))
        self.assertEqual(tuple(page.ordered), tuple(page.tabs))
        self.assertEqual(page.top.toolTip(), w.t("launches_hint"))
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
        w.resize(920, 560)
        for i, lang in enumerate(LANGUAGES):
            with self.subTest(lang=lang):
                w.languages.setCurrentIndex(i)
                self.app.processEvents()
                self.assertEqual(page.heading.text(), TEXT["dashboard"][i])
                self.assertGreaterEqual(page.search.width(), page.search.minimumWidth())
                for mode, tab in page.tabs.items():
                    self.assertEqual(tab.text(), TEXT[mode][i])
                    self.assertGreaterEqual(tab.width(), tab.sizeHint().width())
                    self.assertFalse(tab.geometry().intersects(page.search.geometry()))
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
        self.assertIn(w.t("local_error"), page.hint.text())
        self.assertEqual(page.counts, {"Roms/GB/Snow.gb": 1})
        self.assertFalse(self.message.called)

    def test_dashboard_counts_do_not_select_a_tab_or_include_removed_games(self):
        self.connect_card()
        w = self.window
        w.nav["dashboard"].click()
        page = w.dashboard
        records = tuple(replace(r, added=datetime(2026, 1, 1)) for r in page.activity.records)
        history = replace(page.activity, records=records)
        current = records[0].game
        page.load(self.root, history, {current.rom: 4, "removed.gb": 9}, reset=True)
        self.assertEqual(page.mode, "added")
        self.assertEqual(page.top.full[1:], (current.title, w.t("at_least", n=4)))
        self.assertEqual(page.counts, {current.rom: 4})
        timed = replace(history, records=tuple(replace(r, seconds=60) for r in records))
        page.load(self.root, timed, {current.rom: 0, "removed.gb": 9}, reset=True)
        self.assertEqual(page.mode, "playtime")
        self.assertEqual(page.model.ranks, [1, 1])
        self.assertEqual(page.top.full[1:], ("—", w.t("no_history")))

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
        data = bytearray(4096)
        data[0xB2], data[0xBD] = 0x96, 0x51
        path.write_bytes(data)
        selected = []

        def select_game():
            dialog = QApplication.activeModalWidget()
            dialog.system.setCurrentText("GBA")
            btn = next(b for b in dialog.findChildren(QPushButton) if b.text() == w.t("browse"))
            btn.click()
            selected.append(dialog.rom.text())
            selected.append(dialog.commit.isEnabled())
            spin_until(lambda: dialog.pending is None)
            selected.append(dialog.state)
            if dialog.commit.isEnabled():
                dialog.commit.click()
            else:
                dialog.reject()

        with patch("trimui.dialogs.QFileDialog.getOpenFileName", return_value=(str(path), "")):
            QTimer.singleShot(20, select_game)
            w.action.click()
        self.idle()
        self.assertEqual(selected, [str(path), False, "warn"])  # No launcher in the test card.
        self.assertEqual((self.rom.parent / path.name).read_bytes(), data)
        self.assertEqual(w.count.text(), "3")

    def test_check_before_copy_and_recheck_on_system_change(self):
        (self.root / "Emus/GBA").mkdir()
        (self.root / "Emus/GBA/demo.sh").write_text("# demo")
        (self.root / "Emus/GBA/config.json").write_text(json.dumps({
            "launch": "demo.sh", "launchlist": [{"name": "Example", "launch": "demo.sh"}]
        }))
        self.connect_card()
        w = self.window
        path = self.root.parent / "test.gba"
        data = bytearray(4096)
        data[0xB2], data[0xBD] = 0x96, 0x51
        path.write_bytes(data)
        d = dialogs.Install(w, w.platforms, "GBA")
        d.show()
        d.rom.setText(str(path))
        spin_until(lambda: d.pending is None)
        self.assertEqual(d.state, "ok")
        self.assertTrue(d.commit.isEnabled())
        self.assertEqual(d.engine.text(), "Example")
        d.system.setCurrentText("GB")
        self.assertFalse(d.commit.isEnabled())
        spin_until(lambda: d.pending is None)
        self.assertEqual(d.state, "block")
        self.assertEqual(d.rom.text(), str(path))
        self.assertFalse(d.commit.isEnabled())
        d.accept()
        self.assertTrue(d.isVisible())
        d.system.setCurrentText("GBA")
        d.art.setText(str(path))
        spin_until(lambda: d.pending is None)
        self.assertEqual(d.detail.text(), w.t("check_cover"))
        self.assertFalse(d.commit.isEnabled())
        d.art.clear()
        spin_until(lambda: d.pending is None)
        self.assertEqual(d.state, "ok")
        path.write_bytes(b"corrupt")
        d.retry.click()
        spin_until(lambda: d.pending is None)
        self.assertEqual(d.detail.text(), w.t("check_invalid"))
        self.assertFalse(d.commit.isEnabled())
        path.write_bytes(bytes(4096))
        d.retry.click()
        spin_until(lambda: d.pending is None)
        self.assertEqual(d.state, "warn")
        self.assertEqual(d.commit.text(), w.t("check_copy"))
        d.reject()
        self.assertFalse((self.rom.parent / path.name).exists())

    def test_stale_background_game_checks_cannot_enable_copy(self):
        self.connect_card()
        w = self.window
        d = dialogs.Install(w, w.platforms, "GBA")
        with patch("trimui.dialogs.submit") as job:
            d.rom.setText("first.gba")
            previous, first = job.call_args.args[1], d.pending
            d.rom.setText("next.gba")
            current, second = job.call_args.args[1], d.pending
            self.assertTrue(first.is_set())
            previous(Mock(), None)
            self.assertFalse(d.commit.isEnabled())
            d.reject()
            self.assertTrue(second.is_set())
            self.app.processEvents()
            current(Mock(), None)
            self.assertIsNone(d.review)

    def test_translated_templates(self):
        for key, strings in TEXT.items():
            self.assertEqual(len(strings), len(LANGUAGES), key)
            fields = [{f for _, f, _, _ in Formatter().parse(s) if f} for s in strings]
            self.assertTrue(all(f == fields[0] for f in fields), key)

    def test_organize_filter_and_note_without_touching_card(self):
        from trimui.organizer import Editor, Collections
        (self.root / "Roms/favourite2.json").write_text('{"rompath":"Roms/GB/Snow.gb"}')
        self.connect_card()
        w = self.window
        w.scope.setCurrentIndex(w.scope.findData("favorites"))
        self.assertEqual(w.count.text(), "1")
        self.assertTrue(w.grid.entries.items[0].starred)
        w.nav["toolbox"].click()
        w.context_help()
        self.assertEqual(w.guide.current, "tools_overview")
        w.guide.jump.click()
        self.assertEqual(w.page, "toolbox")
        w.data.change_group("", "Arcade")
        w.refresh()
        self.idle()
        seen = []

        def check_one():
            modal = QApplication.activeModalWidget()
            if isinstance(modal, Collections):
                modal.items.item(0).setCheckState(Qt.Checked)
                seen.append(modal.count.text())
                modal.save.click()
            else:
                modal.reject()

        QTimer.singleShot(30, check_one)
        w.toolbox.tiles["organize"][0].click()
        self.assertEqual(seen, ["1"])
        w.nav["games"].click()
        w.scope.setCurrentIndex(w.scope.findData("group/Arcade"))
        self.assertEqual(w.count.text(), "1")
        d = Editor(w, w.grid.entries.items[0])
        d.alias.setText("첫눈")
        d.memo.setPlainText("level 2")
        d.finished_box.setChecked(True)
        d.accept()
        w.refresh()
        self.idle()
        w.scope.setCurrentIndex(w.scope.findData("finished_game"))
        w.search.setText("첫눈")
        self.assertEqual(w.grid.entries.items[0].title, "첫눈")
        self.assertEqual((self.root / "Roms/GB/Snow.gb").read_bytes(), b"snow")

    def test_opt_in_save_history_captures_on_reconnection_only(self):
        from trimui import snapshots
        from trimui.toolbox import SaveHistory
        self.connect_card()
        w = self.window
        token = w.token
        self.assertFalse(self.vault.exists())
        d = SaveHistory(w)
        spin_until(lambda: not d.busy)
        d.auto.click()
        d.reject()
        w.refresh()
        self.idle()
        self.assertFalse(self.vault.exists())
        self.drives.return_value = []
        w.poll()
        self.idle()
        self.connect_card()
        self.assertEqual(len(snapshots.versions(self.vault, token)), 1)
        d = SaveHistory(w)
        spin_until(lambda: not d.busy)
        self.assertTrue(d.auto.isChecked())
        self.assertTrue(d.restore.isEnabled())
        d.search.setText("no such file")
        self.assertFalse(d.restore.isEnabled())
        d.reject()

    def test_low_space_rechecks_same_input_after_cleanup(self):
        import shutil
        self.connect_card()
        w = self.window
        incoming = self.root.parent / "new.gba"
        incoming.write_bytes(bytes(4096))
        d = dialogs.Install(w, w.platforms, "GBA")
        d.show()
        with patch.object(shutil, "disk_usage", return_value=Mock(free=42)):
            d.rom.setText(str(incoming))
            spin_until(lambda: not d.pending)
        self.assertTrue(d.cleanup.isVisible())
        with patch.object(w, "storage") as storage:
            d.cleanup.click()
            spin_until(lambda: not d.pending)
            self.assertGreater(storage.call_args.args[0], 0)
            self.assertIn("roms/gba/new.gba", storage.call_args.args[1])
        self.assertEqual(d.state, "warn")
        self.assertTrue(d.commit.isEnabled())
        self.assertFalse(d.cleanup.isVisible())
        self.assertEqual(d.rom.text(), str(incoming))
        d.reject()

    def test_install_with_batch_space_recovery_and_restore(self):
        import shutil
        from trimui import transfer
        from trimui.storage import StorageDialog
        self.connect_card()
        w = self.window
        incoming = self.root.parent / "new.gba"
        data = bytearray(4096)
        data[0xB2], data[0xBD] = 0x96, 0x51
        incoming.write_bytes(data)
        usage = shutil.disk_usage

        def shortage(path):
            actual = usage(path)
            if Path(path) == self.root and self.rom.exists():
                return actual._replace(free=len(data) + transfer._SPACE_MARGIN - 5)
            return actual

        steps = []

        def select_archive():
            s = QApplication.activeModalWidget()
            if not isinstance(s, StorageDialog):
                return
            if s.running:
                QTimer.singleShot(10, select_archive)
                return
            for i in range(s.tree.topLevelItemCount()):
                row = s.tree.topLevelItem(i)
                if row.text(0) == self.rom.name:
                    row.setCheckState(0, Qt.Checked)
            if s.review.isEnabled():
                steps.append("archive")
                with patch("trimui.storage.Panel.exec", return_value=1):
                    s.review.click()
            else:
                s.reject()

        def select_game():
            d = QApplication.activeModalWidget()
            d.system.setCurrentText("GBA")
            d.rom.setText(str(incoming))
            spin_until(lambda: not d.pending)
            steps.append(d.state)
            if d.cleanup.isVisible():
                QTimer.singleShot(15, select_archive)
                d.cleanup.click()
                spin_until(lambda: not d.pending and not w.scan_busy and not w.poll_busy)
                steps.append(d.state)
            if d.commit.isEnabled():
                d.commit.click()
            else:
                d.reject()

        with patch.object(shutil, "disk_usage", side_effect=shortage), patch("trimui.storage.message"):
            QTimer.singleShot(20, select_game)
            w.action.click()
            self.idle()
        self.assertEqual(steps, ["block", "archive", "warn"])
        self.assertEqual((self.rom.parent / incoming.name).read_bytes(), data)
        self.assertFalse(self.rom.exists())
        self.assertFalse(self.save.exists())
        self.assertEqual(len(w.copies), 1)
        transfer.restore(self.root, w.copies[0].backup)
        self.assertEqual(self.rom.read_bytes(), b"sunrise")
        self.assertEqual(self.save.read_bytes(), b"save")
