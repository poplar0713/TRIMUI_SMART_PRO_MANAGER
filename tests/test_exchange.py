"""Exercise the PC library and transfer review without accessing a mounted console."""
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PySide6.QtCore import QSettings, Qt, QUrl
from PySide6.QtWidgets import QPushButton

from main import application
from tests.test_window import spin_until
from trimui import exchange, library_text, sync_ops, transfer
from trimui.folders import LibraryFolders, registered
from trimui.i18n import LANGUAGES
from trimui.library import Game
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
        d = LibraryFolders(w, [self.pc])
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
            self.assertEqual(d.select_button.text(), d.t("select_passed"))
            self.assertEqual(d.select_button.accessibleDescription(), d.t("passed_tip"))
            d.clear()
            self.assertFalse(d.apply.isEnabled())
            d.select_button.click()
            self.assertEqual(len(d.selected()), 2)
            self.assertTrue(d.apply.isEnabled())
            d.reject()
            d.deleteLater()
            self.app.processEvents()
        self.assertEqual(list((self.card / "Roms/GBA").iterdir()), [])

    def test_sync_label_explains_both_states_in_each_language(self):
        self.connect()
        for code in LANGUAGES:
            with self.subTest(lang=code):
                self.w.languages.setCurrentIndex(self.w.languages.findData(code))
                d = self.loaded(exchange.Exchange(self.w))
                self.assertEqual(d.select_button.text(), d.t("select_safe"))
                self.assertNotEqual(d.select_button.text(), d.t("select_passed"))
                self.assertIn(d.select_button.text(), d.selection_hint.text())
                if code == "ko":
                    self.assertEqual(d.select_button.text(), "PC 동기화")
                for state in ("pc", "card"):
                    self.assertIn(d.t(state), d.select_button.accessibleDescription())
                    self.assertIn(d.t(state), d.select_button.toolTip())
                d.reject()
                d.deleteLater()
                self.app.processEvents()

    def test_recommend_large_card_is_one_preview_and_never_transfers(self):
        self.connect()
        games = []
        for i in range(500):
            title = f"Sunrise {i:03d}"
            rom = f"Roms/GBA/{title}.gba"
            games.append(Game(title, "GBA", rom, None, (rom,), (), 4096, True))
        with patch("trimui.library.scan", return_value=games):
            d = self.loaded(exchange.Exchange(self.w))
        self.addCleanup(d.reject)
        self.assertFalse(d.selected())
        recommend = next(b for b in d.findChildren(QPushButton) if b.text() == d.t("select_safe"))
        model = d.tree.model()
        notifications = []
        model.dataChanged.connect(lambda *_: notifications.append(1))

        def click(expected=1):
            # Avoid a separate round of painting and column sizing for each game.
            notifications.clear()
            recommend.click()
            self.assertEqual(len(notifications), expected)

        # Enough PC space for everything except one game.
        d.pc_free = 499 * 4096 + transfer._SPACE_MARGIN
        with patch.object(sync_ops, "apply") as apply:
            d.query.setText("sunrise 00")
            click()
            self.assertEqual(d.selected(), [(j, "backup") for j in d.items[:10]])
            self.assertTrue(d.apply.isEnabled())
            self.assertEqual(d.direction.currentData(), "backup")
            d.query.clear()
            with patch.object(sync_ops, "preview", wraps=sync_ops.preview) as preview:
                click()
                self.assertEqual(preview.call_count, 1)
            self.assertEqual(d.selected(), [(j, "backup") for j in d.items])
            self.assertEqual(len(d.selected()), 500)
            last = d.tree.topLevelItem(499)
            self.assertEqual(last.checkState(0), Qt.Checked)
            self.assertEqual(last.text(4), "SD → PC")
            self.assertFalse(d.apply.isEnabled())
            self.assertIn(d.t("err_space"), d.summary.text())
            first = model.index(0, 0)
            model.setData(first, Qt.Unchecked, Qt.CheckStateRole)
            self.assertEqual(len(d.selected()), 499)
            self.assertTrue(d.apply.isEnabled())
            self.assertEqual(d.direction.currentData(), "")
            click()
            click(expected=0)
            self.assertEqual(len(d.selected()), 500)
            self.assertFalse(d.apply.isEnabled())
            notifications.clear()
            d.clear()
            self.assertEqual(len(notifications), 1)
            self.assertEqual(last.checkState(0), Qt.Unchecked)
            self.assertEqual(last.text(4), "—")
            self.assertFalse(d.selected())
            self.assertFalse(d.apply.isEnabled())
            self.assertEqual(d.direction.currentData(), "")
            self.assertFalse(d.changed)
            apply.assert_not_called()
        self.assertFalse(self.vault.exists())

    def test_recommend_keeps_conflicting_targets_blocked_and_skips_review(self):
        self.connect()
        jobs = []
        for title, state in [("Dawn", "pc"), ("DAWN", "pc"), ("Sunset", "review")]:
            target = f"Roms/GBA/{title}.gba"
            jobs.append(sync_ops.Job(title, "GBA", state, target, ("install",), sizes=((target, 4096),)))
        with patch.object(sync_ops, "prepare", return_value=jobs):
            d = self.loaded(exchange.Exchange(self.w))
        self.addCleanup(d.reject)
        d.suggest()
        self.assertEqual(d.selected(), [(jobs[0], "install"), (jobs[1], "install")])
        self.assertIn(d.t("conflict"), d.summary.text())
        self.assertFalse(d.apply.isEnabled())
        model = d.tree.model()
        model.setData(model.index(1, 0), Qt.Unchecked, Qt.CheckStateRole)
        self.assertTrue(d.apply.isEnabled())
        self.assertEqual(d.selected(), [(jobs[0], "install")])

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
