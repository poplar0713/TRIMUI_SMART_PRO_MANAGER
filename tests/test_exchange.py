"""Exercise the PC library and transfer review without accessing a mounted console."""
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PySide6.QtCore import QSettings, Qt, QUrl

from main import application
from tests.test_window import spin_until
from trimui import exchange, library_text
from trimui.i18n import LANGUAGES
from trimui.window import Manager


class ExchangeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = application()

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = base = Path(tmp.name)
        self.card = base / "card"
        self.pc = base / "My games"
        self.vault = base / "copies"
        for path in [self.pc, self.card / "Roms/GBA", self.card / "Emus/GBA", self.card / "Imgs"]:
            path.mkdir(parents=True)
        (self.card / "Emus/GBA/config.json").write_text('{"launch":"launch.sh"}')
        (self.card / "Emus/GBA/launch.sh").write_text("#")
        self.rom = self.pc / "Amber Peak.gba"
        data = bytearray(4096)
        data[178], data[189] = 0x96, 0x51
        self.rom.write_bytes(data)
        config = QSettings(str(base / "settings.ini"), QSettings.IniFormat)
        config.setValue("vault", str(self.vault))
        self.enterContext(patch("trimui.window.QSettings", return_value=config))
        self.enterContext(patch("trimui.window.activity_directory", return_value=base / "metadata"))
        self.enterContext(patch("trimui.identify.index_file", return_value=base / "absent"))
        self.drives = self.enterContext(patch("trimui.library.discover", return_value=[]))
        self.alert = self.enterContext(patch("trimui.window.message"))
        self.enterContext(patch("trimui.exchange.message"))
        self.w = Manager()
        self.w.timer.stop()
        self.w.setAttribute(Qt.WA_DontShowOnScreen)
        self.w.show()
        self.addCleanup(self.w.close)
        self.idle()

    def idle(self):
        spin_until(lambda: not (self.w.initial or self.w.vault_busy or self.w.scan_busy or self.w.poll_busy))

    def connect(self):
        self.drives.return_value = [self.card]
        self.w.refresh()
        self.idle()
        self.assertEqual(self.w.root, self.card)

    def loaded(self, dialog):
        dialog.setAttribute(Qt.WA_DontShowOnScreen)
        dialog.show()
        spin_until(lambda: dialog.cancel is None)
        self.assertFalse(self.alert.called, self.alert.call_args)
        return dialog

    def test_offline_folders_then_preview_and_install(self):
        w = self.w
        w.navigate("backups")
        d = exchange.Sources(w, [self.pc])
        d.accept()
        w.read_vault()
        self.idle()
        self.assertEqual(w.copies[0].source, self.rom)
        self.assertFalse(self.vault.exists())
        self.connect()
        d = self.loaded(exchange.Exchange(w))
        self.assertEqual(len(d.items), 1)
        self.assertEqual(d.items[0].system, "GBA")
        self.assertFalse(d.apply.isEnabled())
        item = d.tree.topLevelItem(0)
        item.setCheckState(0, Qt.Checked)
        self.assertTrue(d.apply.isEnabled())
        self.assertEqual(d.selected()[0][1], "install")
        with patch("trimui.exchange.Panel.exec", return_value=0):
            d.confirm()
        dest = self.card / "Roms/GBA" / self.rom.name
        self.assertFalse(dest.exists())
        with patch("trimui.exchange.Panel.exec", return_value=1):
            d.confirm()
            spin_until(lambda: d.cancel is None)
        self.assertTrue(d.changed)
        self.assertEqual(dest.read_bytes(), self.rom.read_bytes())
        d = self.loaded(exchange.Exchange(w))
        self.assertEqual(d.items[0].state, "linked")
        d.reject()

    def test_audit_reveals_corrupt_manifest(self):
        bad = self.vault / "Test"
        bad.mkdir(parents=True)
        (bad / "manifest.json").write_text("[]")
        self.w.read_vault()
        self.idle()
        self.w.navigate("backups")
        self.assertTrue(self.w.pc_warning.isVisible())
        d = self.loaded(exchange.Audit(self.w))
        self.assertEqual(d.tree.topLevelItemCount(), 1)
        self.assertIn("manifest.json", d.problems.item(0).text())
        d.reject()

    def test_multiselect_and_deselect_with_all_languages(self):
        self.connect()
        (self.pc / "Other.gba").write_bytes(self.rom.read_bytes() + b"A")
        for code in LANGUAGES:
            self.w.languages.setCurrentIndex(self.w.languages.findData(code))
            d = self.loaded(exchange.Exchange(self.w, [self.pc]))
            self.assertEqual(len(d.items), 2)
            self.assertEqual(d.t("sync"), library_text.language(code)("sync"))
            d.clear()
            self.assertFalse(d.apply.isEnabled())
            d.suggest()
            self.assertEqual(len(d.selected()), 2)
            self.assertTrue(d.apply.isEnabled())
            d.reject()
            d.deleteLater()
            self.app.processEvents()
        self.assertEqual(list((self.card / "Roms/GBA").iterdir()), [])

    def test_drop_never_confirms_a_move_to_the_source(self):
        event = Mock()
        event.mimeData.return_value.urls.return_value = [QUrl.fromLocalFile(str(self.rom))]
        event.possibleActions.return_value = Qt.MoveAction
        self.w.dragEnterEvent(event)
        event.accept.assert_not_called()
        event.possibleActions.return_value = Qt.MoveAction | Qt.CopyAction
        self.w.dragEnterEvent(event)
        event.setDropAction.assert_called_once_with(Qt.CopyAction)
        event.accept.assert_called_once()
        event.acceptProposedAction.assert_not_called()

    def test_recheck_cannot_reselect_a_deselected_game(self):
        self.connect()
        d = self.loaded(exchange.Exchange(self.w, [self.rom]))
        self.assertTrue(d.decision)
        d.clear()
        d.scan()
        spin_until(lambda: d.cancel is None)
        self.assertFalse(d.decision)
        self.assertFalse(d.apply.isEnabled())
        d.reject()

    def test_cancel_is_not_a_success_notification(self):
        from threading import Event
        self.connect()
        d = self.loaded(exchange.Exchange(self.w, [self.rom]))
        d.executing = d.selected()
        d.cancel = Event()
        d.cancel.set()
        with patch("trimui.exchange.message") as notice:
            d.finish(d.completed, ([], []), None)
        self.assertNotEqual(notice.call_args.args[1], d.t("success"))
        self.assertIn("0 / 1", notice.call_args.args[2])
