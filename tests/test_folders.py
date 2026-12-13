"""Exercise PC library settings using an isolated INI file and a synthetic card."""
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PySide6.QtCore import QSettings, Qt

from main import application
from tests.test_window import spin_until
from trimui import library, pc_library, transfer
from trimui.folders import LibraryFolders, registered
from trimui.window import Manager


class FolderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = application()

    def setUp(self):
        base = Path(self.enterContext(TemporaryDirectory()))
        self.old, self.new = base / "previous", base / "new copies"
        self.card, self.source = base / "card", base / "PC 게임"
        self.file = self.source / "Dawn.gba"
        for path in (self.card / "Roms/GBA", self.card / "Emus", self.card / "Imgs",
                     self.new, self.source):
            path.mkdir(parents=True)
        self.file.write_bytes(b"pc game")
        self.ini = str(base / "settings.ini")
        self.settings = QSettings(self.ini, QSettings.IniFormat)
        self.settings.setValue("vault", str(self.old))
        self.enterContext(patch("trimui.window.QSettings", return_value=self.settings))
        self.enterContext(patch("trimui.window.activity_directory", return_value=base / "metadata"))
        self.enterContext(patch("trimui.library.discover", return_value=[]))
        self.enterContext(patch("trimui.window.message"))
        self.notice = self.enterContext(patch("trimui.folders.message"))
        self.w = Manager()
        self.w.timer.stop()
        self.w.setAttribute(Qt.WA_DontShowOnScreen)
        self.w.show()
        self.addCleanup(self.w.close)
        self.w.navigate("backups")
        self.idle()

    def idle(self):
        w = self.w
        spin_until(lambda: not (w.initial or w.poll_busy or w.scan_busy or w.vault_busy))

    def edit(self, change, *, save=True, paths=()):
        def run(dialog):
            self.assertIsInstance(dialog, LibraryFolders)
            change(dialog)
            if save:
                dialog.save.click()
            else:
                dialog.reject()
            return dialog.result()

        with patch.object(self.w, "run_dialog", side_effect=run) as opened:
            self.w.manage_folders(paths)
            opened.assert_called_once()
        self.idle()

    def test_cancel_then_save_and_reopen_both_locations(self):
        self.assertTrue(self.w.location.isVisible())
        self.assertEqual(self.w.action.text().strip(), self.w.lt("manage_folders"))
        with patch.object(self.w, "manage_folders") as manage:
            self.w.action.click()
            manage.assert_called_once()

        def choose(dialog):
            with patch("trimui.folders.QFileDialog.getExistingDirectory", return_value=str(self.new)):
                dialog.change.click()
            dialog.system.setCurrentIndex(dialog.system.findData("GBA"))
            dialog.add([self.source])
            self.assertEqual(dialog.path.text(), str(self.new))
            self.assertEqual(dialog.count.text(), "1")
            self.assertEqual(self.w.vault, self.old)
            self.assertFalse(registered(self.settings))

        self.edit(choose, save=False)
        self.assertEqual(self.settings.value("vault"), str(self.old))
        self.assertFalse(registered(self.settings))
        self.assertFalse(self.w.copies)
        self.edit(choose)
        persisted = QSettings(self.ini, QSettings.IniFormat)
        self.assertEqual(persisted.value("vault"), str(self.new))
        self.assertEqual(registered(persisted), {str(self.source): "GBA"})
        self.assertEqual(self.w.path.toolTip(), str(self.new))
        self.assertEqual(self.w.vault, self.new)
        self.assertEqual([item.source for item in self.w.copies], [self.file])

        def reopen(dialog):
            self.assertEqual(dialog.path.text(), str(self.new))
            item = dialog.list.topLevelItem(0)
            self.assertEqual((item.text(0), item.text(1)), (str(self.source), "GBA"))

        self.edit(reopen, save=False)
        self.notice.assert_not_called()
        self.w.context_help()
        self.assertEqual(self.w.guide.current, "library_folders")

    def test_empty_library_shortcut_and_opening_the_active_backup_folder(self):
        self.assertEqual(self.w.prompt.text(), self.w.lt("add_folder"))
        with patch("trimui.window.QFileDialog.getExistingDirectory", return_value=str(self.source)), \
                patch.object(self.w, "manage_folders") as manage:
            self.w.prompt.click()
            manage.assert_called_once_with([self.source])
        self.assertFalse(registered(self.settings))
        self.edit(lambda dialog: dialog.set_vault(self.new))
        with patch("trimui.window.QDesktopServices.openUrl", return_value=True) as launch:
            self.w.open_vault.click()
            self.assertEqual(Path(launch.call_args.args[0].toLocalFile()), self.new)
        self.assertFalse(self.old.exists())

    def test_switch_backups_and_unlink_keep_all_files(self):
        (self.card / "Roms/GBA/Night.gba").write_bytes(b"console game")
        backup = transfer.backup(self.card, self.old, library.scan(self.card)[0])
        self.edit(lambda d: None, paths=[self.file])
        self.assertEqual(len(self.w.copies), 2)

        def unlink(dialog):
            dialog.set_vault(self.new)
            dialog.list.topLevelItem(0).setSelected(True)
            dialog.remove.click()
            self.assertEqual(dialog.count.text(), "0")

        self.edit(unlink)
        self.assertFalse(self.w.copies)
        self.assertFalse(registered(self.settings))
        self.assertEqual(self.file.read_bytes(), b"pc game")
        self.assertEqual(pc_library.inspect_backup(backup.folder).status, "verified")
        self.assertEqual(list(self.new.iterdir()), [])
        self.edit(lambda d: d.set_vault(self.old))
        self.assertEqual([item.backup for item in self.w.copies], [backup])

    def test_card_and_overlap_are_rejected_without_partial_registration(self):
        dialog = LibraryFolders(self.w)
        dialog.set_vault(self.new)
        dialog.add([self.file, self.new])
        self.assertFalse(dialog.sources)
        self.assertIn(dialog.t("folder_overlap"), self.notice.call_args.args[2])
        dialog.add([self.source])
        for path, reason in ((self.source, "folder_overlap"), (self.card / "Imgs", "card_folder")):
            dialog.set_vault(path)
            self.assertIn(dialog.t(reason), self.notice.call_args.args[2])
            self.assertEqual(dialog.vault, self.new)
        dialog.add([self.card])
        self.assertIn(dialog.t("card_folder"), self.notice.call_args.args[2])
        self.assertEqual(dialog.sources, {str(self.source): ""})
        # Recheck the destination on save, even if it was a PC folder when picked.
        for name in ("Roms", "Emus", "Imgs"):
            (self.new / name).mkdir()
        self.notice.reset_mock()
        dialog.accept()
        self.assertIn(dialog.t("card_folder"), self.notice.call_args.args[2])
        self.assertEqual(self.settings.value("vault"), str(self.old))
        self.assertFalse(registered(self.settings))
        dialog.reject()

    def test_default_and_failed_save_rollback(self):
        default = self.old.parent / "TRIMUI Backups"
        with patch.object(pc_library, "DEFAULT_VAULT", default):
            dialog = LibraryFolders(self.w, [self.file])
            dialog.reset.click()
            self.assertFalse(dialog.reset.isEnabled())
            self.assertEqual(dialog.path.text(), str(default))
            with patch.object(self.settings, "status", return_value=QSettings.AccessError):
                dialog.accept()
            self.assertEqual(self.notice.call_args.args[2], dialog.t("folder_failure"))
            self.assertEqual(self.settings.value("vault"), str(self.old))
            self.assertFalse(self.settings.contains("pc/paths"))
            dialog.reject()
            self.edit(lambda d: d.reset.click())
        self.assertEqual(self.w.vault, default)
        self.assertFalse(default.exists())
