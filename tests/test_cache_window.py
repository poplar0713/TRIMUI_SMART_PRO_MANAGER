"""Exercise stock game list warnings on an isolated, disposable PSP card."""
from contextlib import closing
from functools import partial
import os
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
from threading import Event
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QSettings, Qt
from PySide6.QtWidgets import QApplication

from main import application
from tests.test_psp_metadata import _iso
from tests.test_window import spin_until
from trimui import cache_repair, cache_status, transfer
from trimui.cache_text import cache_text, HELP
from trimui.exchange import _apply_with_status
from trimui.game_lists import GameLists
from trimui.i18n import LANGUAGES, translator
from trimui.sync_ops import Job
from trimui.window import Manager


class CacheWindowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = application()

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.pc = Path(tmp.name)
        self.root = self.pc / "card"
        self.roms = self.root / "Roms/PSP"
        self.cache = self.roms / "PSP_cache7.db"
        self.vault = self.pc / "vault"
        self.roms.mkdir(parents=True)
        (self.root / "Imgs/PSP").mkdir(parents=True)
        launcher = self.root / "Emus/PPSSPP"
        launcher.mkdir(parents=True)
        (launcher / "config.json").write_text(
            '{"rompath":"../../Roms/PSP","imgpath":"../../Imgs/PSP","launch":"launch.sh"}')
        (launcher / "launch.sh").write_text("# test launcher")
        (self.roms / "Cloud.iso").write_bytes(_iso())
        settings = QSettings(str(self.pc / "settings.ini"), QSettings.IniFormat)
        settings.setValue("vault", str(self.vault))
        settings.setValue("language", "ko")
        self.enterContext(patch("trimui.window.QSettings", return_value=settings))
        self.enterContext(patch("trimui.window.activity_directory", return_value=self.pc / "activity"))
        self.drives = self.enterContext(patch("trimui.library.discover", return_value=[self.root]))
        self.message = self.enterContext(patch("trimui.window.message"))
        self.addCleanup(QApplication.setLayoutDirection, self.app.layoutDirection())

    def stock_cache(self):
        with closing(sqlite3.connect(":memory:")) as db:
            db.execute("""CREATE TABLE PSP_roms (id INTEGER PRIMARY KEY AUTOINCREMENT,
                disp TEXT NOT NULL,path TEXT NOT NULL,imgpath TEXT NOT NULL,type INTEGER DEFAULT 0,
                ppath TEXT NOT NULL,pinyin TEXT NOT NULL,cpinyin TEXT NOT NULL,opinyin TEXT NOT NULL)""")
            db.execute("""INSERT INTO PSP_roms VALUES (NULL, 'Edited name',
                '/mnt/SDCARD/Emus/PPSSPP/../../Roms/PSP/Cloud.iso',
                '', 0, '.', 'Cloud', 'Cloud', 'Cloud')""")
            db.commit()
            self.cache.write_bytes(db.serialize())

    def idle(self):
        w = self.window
        spin_until(lambda: not (w.initial or w.poll_busy or w.scan_busy or w.vault_busy or w.progress))

    def connect_card(self):
        self.window = w = Manager()
        self.addCleanup(w.close)
        w.setAttribute(Qt.WA_DontShowOnScreen)
        w.show()
        w.timer.stop()
        self.idle()
        self.assertEqual(w.root, self.root)
        return w

    def statuses(self):
        return {entry.game.title: entry.status for entry in self.window.grid.entries.items}

    def install_game(self):
        w = self.window
        source = self.pc / "Wind.iso"
        source.write_bytes(_iso())
        w.start(self.root, w.token, partial(transfer.install, self.root, "PSP", source),
                installed=("PSP", "Roms/PSP/Wind.iso"))
        self.idle()
        self.assertEqual((self.roms / source.name).read_bytes(), source.read_bytes())
        self.assertEqual(self.message.call_args.args[1], w.t("success"))
        return self.message.call_args.args[2]

    def test_scan_warns_read_only_and_routes_to_the_missing_game(self):
        self.stock_cache()
        (self.roms / "River.iso").write_bytes(_iso())
        before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        w = self.connect_card()
        report = w.cache_reports["PSP"]
        self.assertEqual([g.rom for g in report.missing], ["Roms/PSP/River.iso"])
        self.assertTrue(w.cache_warning.isVisible())
        korean = w.cache_warning.text()
        self.assertIn("1", korean)
        self.assertFalse(self.statuses()["Cloud"])
        self.assertEqual(self.statuses()["River"], cache_text("ko", "tab"))
        w.languages.setCurrentIndex(w.languages.findData("en"))
        self.assertNotEqual(w.cache_warning.text(), korean)
        self.assertIn(cache_text("en", "missing", n=1), w.cache_warning.text())
        self.assertEqual(self.statuses()["River"], cache_text("en", "tab"))
        with patch.object(w, "tool", autospec=True) as open_tool:
            w.cache_warning.click()
            open_tool.assert_called_once_with("repair", game=report.missing[0])
        w.navigate("backups")
        self.idle()
        self.assertFalse(w.cache_warning.isVisible())
        w.navigate("games")
        self.assertTrue(w.cache_warning.isVisible())
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()})
        self.assertFalse(list(self.vault.rglob("*.db")))
        self.message.assert_not_called()
        self.drives.return_value = []
        w.poll()
        self.idle()
        self.assertFalse(w.cache_reports)
        self.assertFalse(w.cache_warning.isVisible())

    def test_install_automatically_checks_list_and_refresh_clears_repaired_game(self):
        self.stock_cache()
        before = self.cache.read_bytes()
        w = self.connect_card()
        self.assertFalse(w.cache_warning.isVisible())
        summary = self.install_game()
        self.assertIn(cache_text(w.lang, "missing", n=1), summary)
        self.assertIn("Roms/PSP/Wind.iso", summary)
        self.assertIn(cache_text(w.lang, "tab"), summary)
        self.assertEqual(self.cache.read_bytes(), before)
        self.assertTrue(w.cache_warning.isVisible())
        report = w.cache_reports["PSP"]
        self.assertEqual([g.title for g in report.missing], ["Wind"])
        backup = cache_repair.repair(self.root, w.token, self.vault, report)
        self.assertEqual(backup.read_bytes(), before)
        w.reload.click()
        self.idle()
        self.assertFalse(w.cache_warning.isVisible())
        self.assertFalse(w.cache_reports["PSP"].missing)
        self.assertEqual(self.statuses(), {"Cloud": "", "Wind": ""})

    def test_absent_or_damaged_list_does_not_offer_automatic_repair(self):
        w = self.connect_card()
        self.assertEqual(w.cache_reports["PSP"].status, "no_cache")
        self.assertFalse(w.cache_warning.isVisible())
        self.assertFalse(self.cache.exists())
        self.cache.write_bytes(b"not a database")
        w.refresh()
        self.idle()
        self.assertEqual(w.cache_reports["PSP"].status, "unsupported")
        self.assertFalse(w.cache_warning.isVisible())
        self.assertEqual(self.statuses(), {"Cloud": ""})
        self.assertEqual(self.cache.read_bytes(), b"not a database")
        self.message.assert_not_called()
        summary = self.install_game()
        self.assertIn(cache_text(w.lang, "manual"), summary)
        self.assertNotIn(cache_text(w.lang, "registered"), summary)
        self.assertEqual(self.cache.read_bytes(), b"not a database")
        self.assertFalse(w.cache_warning.isVisible())

    def test_only_an_unsupported_subfolder_is_missing(self):
        self.stock_cache()
        before = self.cache.read_bytes()
        nested = self.roms / "Category/Frost.iso"
        nested.parent.mkdir()
        nested.write_bytes(_iso())
        w = self.connect_card()
        report = w.cache_reports["PSP"]
        self.assertEqual([g.title for g in report.unsupported], ["Frost"])
        self.assertFalse(report.missing)
        self.assertFalse(w.cache_warning.isVisible())
        self.assertEqual(self.statuses(), {"Cloud": "", "Frost": ""})
        self.assertEqual(self.cache.read_bytes(), before)

    def test_review_is_explicit_and_only_selected_titles_are_added(self):
        self.stock_cache()
        before = self.cache.read_bytes()
        for name in ("Moon.iso", "Fog.iso"):
            (self.roms / name).write_bytes(_iso())
        w = self.connect_card()
        game = w.cache_missing["Roms/PSP/Moon.iso"]
        dialog = GameLists(w, game)
        dialog.setAttribute(Qt.WA_DontShowOnScreen)
        dialog.show()
        spin_until(lambda: not dialog.busy)
        page = dialog.repair
        self.assertEqual(page.checked, {game.rom})
        self.assertEqual(page.listing.count(), 2)
        page.select.click()
        self.assertEqual(len(page.checked), 2)
        page.clear.click()
        self.assertFalse(page.review.isEnabled())
        for i in range(page.listing.count()):
            item = page.listing.item(i)
            if item.data(Qt.UserRole) == game.rom:
                item.setCheckState(Qt.Checked)
        with patch("trimui.cache_page.Panel.exec", return_value=0):
            page.review.click()
        self.assertFalse(dialog.busy)
        self.assertFalse(dialog.changed)
        self.assertEqual(self.cache.read_bytes(), before)
        self.assertFalse(self.vault.exists())
        with patch("trimui.cache_page.Panel.exec", return_value=1), patch("trimui.cache_page.message") as msg:
            page.review.click()
            spin_until(lambda: not dialog.busy)
            msg.assert_called_once()
        self.assertTrue(dialog.changed)
        self.assertEqual(page.last_backup.read_bytes(), before)
        with patch.object(w, "open_folder") as open_folder:
            page.open_backup.click()
            open_folder.assert_called_once_with(page.last_backup.parent)
        self.assertEqual([g.title for g in page.report.missing], ["Fog"])
        self.assertEqual(cache_status.after_copy(self.root, w.token, [("PSP", game.rom)], "ko"),
                         cache_text("ko", "registered"))
        dialog.tabs[1].click()
        spin_until(lambda: not dialog.busy)
        self.assertEqual(dialog.snapshot.names[game.rom], "Moon")
        self.assertIn("Edited name", dialog.snapshot.names.values())
        dialog._edit("Different")
        self.assertFalse(dialog.tabs[3].isEnabled())
        dialog.discard.click()
        self.assertTrue(dialog.tabs[3].isEnabled())
        dialog.reject()

    def test_locale_coverage_and_manual_refresh_for_missing_cache(self):
        w = self.connect_card()
        for lang in LANGUAGES:
            with self.subTest(lang=lang):
                w.lang, w.t = lang, translator(lang)
                dialog = GameLists(w, repair=True)
                dialog.setAttribute(Qt.WA_DontShowOnScreen)
                dialog.show()
                spin_until(lambda: not dialog.busy)
                page = dialog.repair
                self.assertFalse(page.review.isEnabled())
                self.assertIn("Refresh Roms", page.manual.text())
                self.assertIn(dialog.tabs[3].text(), HELP[lang])
                self.assertIn(page.review.text(), HELP[lang])
                self.assertNotIn("{", HELP[lang])
                dialog.reject()
        self.assertFalse(self.cache.exists())

    def test_sync_checks_installed_and_restored_games_only(self):
        self.stock_cache()
        w = self.connect_card()
        for name in ("First.iso", "Second.iso"):
            (self.roms / name).write_bytes(_iso())
        jobs = [Job(name, "PSP", "pc", "Roms/PSP/" + name)
                for name in ("First.iso", "Second.iso", "Cloud.iso", "Ignored.iso")]
        selected = list(zip(jobs, ("install", "restore", "backup", "install")))
        with patch("trimui.exchange.ops.apply", return_value=(jobs[:3], [(jobs[-1], OSError())])):
            done, errors, text = _apply_with_status(self.root, w.token, self.vault, selected,
                                                    "ko", Event(), lambda *_: None)
        self.assertIn(cache_text("ko", "missing", n=2), text)
        self.assertIn("First.iso", text)
        self.assertIn("Second.iso", text)
        self.assertNotIn("Ignored.iso", text)
        self.assertNotIn("Cloud.iso", text)
        self.assertEqual(len(done), 3)
        self.assertEqual(len(errors), 1)
