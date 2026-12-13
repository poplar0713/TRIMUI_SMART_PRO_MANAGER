"""Storage tools use disposable card directories only."""
from datetime import datetime
import os
from pathlib import Path
from string import Formatter
from tempfile import TemporaryDirectory
from threading import Event
import time
import unittest
from unittest.mock import patch
from zipfile import ZipFile

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QEventLoop, Qt, QTimer
from PySide6.QtWidgets import QApplication

from trimui import library, storage_ops as ops, transfer
from trimui.activity import Record
from trimui.i18n import LANGUAGES
from trimui.storage import StorageDialog, TEXT


class Fixture(unittest.TestCase):
    def setUp(self):
        self.pc = Path(self.enterContext(TemporaryDirectory()))
        self.root = self.pc / "card"
        self.vault = self.pc / "vault"
        self.target = self.pc / "target"
        self.target.mkdir()
        (self.root / "Emus").mkdir(parents=True)
        (self.root / "Imgs").mkdir()
        self.save = "RetroArch/.retroarch/saves/별.srm"
        self.write(self.save, b"shared")
        self.write("Roms/GG/별.gg", b"first")
        self.write("Roms/MS/별.sms", b"second")
        self.write("Roms/GG/A.gg", b"third")
        self.games = library.scan(self.root)
        self.token = transfer.card_token(self.root)

    def write(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def archive(self, **kwargs):
        return ops.archive_batch(self.root, self.vault, self.games, self.token, **kwargs)

    def migrate(self, **kwargs):
        return ops.migrate(self.root, self.target, self.token, **kwargs)


class StorageTests(Fixture):
    def test_favorites_protected_known_dates_and_shared_reclaim(self):
        a, b, c = self.games
        timeline = [Record(c, last_played=datetime(2001, 3, 1)),
                    Record(a, last_played=datetime(2004, 3, 1))]
        rows = ops.candidates(self.root, self.games, self.token, records=timeline)
        self.assertEqual([x.game for x in rows], [c, a, b])
        self.assertEqual([x.reclaim for x in rows], [6, 5, 5])
        self.assertIsNone(rows[-1].played)
        for protected in ((c,), (self.save.upper(),)):
            self.assertFalse(ops.candidates(self.root, self.games, self.token, [a], protected))
            with self.assertRaises(transfer.TransferError):
                self.archive(protected=protected)
        with self.assertRaises(transfer.TransferError):
            self.archive(favorites=[b.rom])
        self.assertFalse(self.vault.exists())

    def test_multi_archive_shared_file_never_removed_and_all_restorable(self):
        copies = self.archive()
        self.assertEqual(len(copies), 3)
        self.assertFalse(library.scan(self.root))
        self.assertEqual((self.root / self.save).read_bytes(), b"shared")
        for copy in transfer.backups(self.vault):
            transfer.restore(self.root, copy)
        self.assertEqual(library.scan(self.root), self.games)

    def test_interruption_never_removes_unverified_files(self):
        cancel = Event()
        with self.assertRaises(ops.Cancelled):
            self.archive(cancel=cancel, progress=lambda done, total: cancel.set())
        self.assertEqual(library.scan(self.root), self.games)
        self.assertLess(len(transfer.backups(self.vault)), len(self.games))

    def test_favorite_added_during_backup_blocks_removal(self):
        def star(*_):
            self.write("Roms/favourite2.json", b'{"rompath":"/mnt/SDCARD/Roms/GG/A.gg"}\n')

        with self.assertRaises(transfer.TransferError) as caught:
            self.archive(progress=star)
        self.assertEqual(caught.exception.code, "changed")
        self.assertEqual(library.scan(self.root), self.games)
        rows = ops.candidates(self.root, self.games, self.token)
        self.assertNotIn(self.games[0], [row.game for row in rows])

    def test_another_sd_card_cannot_be_used_as_the_pc_vault(self):
        for name in ("Roms", "Emus", "Imgs"):
            (self.target / name).mkdir()
        self.vault = self.target / "temporary"
        with self.assertRaises(transfer.TransferError) as caught:
            self.archive()
        self.assertEqual(caught.exception.code, "unsafe")
        self.assertFalse(self.vault.exists())

    def test_stale_manifest_and_failed_verification_abort_whole_batch(self):
        def tampered(*args, **kwargs):
            backup = original(*args, **kwargs)
            (backup.root / backup.game.rom).write_bytes(b"x")
            return backup

        original = transfer.backup
        with patch.object(transfer, "backup", tampered):
            with self.assertRaises(transfer.TransferError) as caught:
                self.archive()
        self.assertEqual(caught.exception.code, "corrupt")
        self.assertEqual(library.scan(self.root), self.games)
        self.write("RetroArch/.retroarch/states/A.state", b"new")
        with self.assertRaises(transfer.TransferError) as caught:
            self.archive()
        self.assertEqual(caught.exception.code, "changed")
        self.assertEqual(len(library.scan(self.root)), 3)

    def test_file_changes_during_commit_roll_back_batch(self):
        def modify_before_commit(done, total):
            if not total:
                self.write(self.games[-1].rom, b"NEW!!!")

        with self.assertRaises(transfer.TransferError) as caught:
            self.archive(progress=modify_before_commit)
        self.assertEqual(caught.exception.code, "changed")
        self.assertEqual(len(library.scan(self.root)), 3)
        self.assertEqual((self.root / self.games[-1].rom).read_bytes(), b"NEW!!!")

    def test_card_change_aborts_each_operation(self):
        with patch.object(transfer, "card_token", return_value=("other",)):
            for action in (self.migrate, self.archive,
                           lambda: ops.diagnose(self.root, self.games, self.token)):
                with self.assertRaises(transfer.TransferError) as caught:
                    action()
                self.assertEqual(caught.exception.code, "card")
        self.assertEqual(list(self.target.iterdir()), [])
        self.assertFalse(self.vault.exists())

    def test_diagnostics_separate_identical_exact_roms_from_equal_size_and_disc_refs(self):
        self.write("Roms/MS/duplicate.sms", b"third")
        self.write("Roms/MS/broken.zip", b"broken")
        self.write("Roms/GG/faulty.zip", b"")
        with ZipFile(self.root / "Roms/GG/faulty.zip", "w") as zf:
            zf.writestr("game.gg", b"CRC_PAYLOAD")
        faulty = self.root / "Roms/GG/faulty.zip"
        faulty.write_bytes(faulty.read_bytes().replace(b"CRC_PAYLOAD", b"CRC_DAMAGED"))
        self.write("Roms/PS/missing.cue", b'FILE "no.bin" BINARY')
        for name in ("one", "two"):
            self.write(f"Roms/PS/{name}/play.cue", b'FILE "track.bin" BINARY')
            self.write(f"Roms/PS/{name}/track.bin", name.encode())
        self.write("Roms/PS/loop.m3u", b"loop.m3u")
        self.write("Roms/GG/unmatched.srm", b"save")
        self.write("Imgs/GG/A.png", b"art")
        self.write("RetroArch/.retroarch/states/absent.state", b"state")
        self.write("Roms/GBA/invalid.gba", b"x")
        self.write("Roms/MS/empty.sms", b"")
        games = library.scan(self.root)
        check = ops.diagnose(self.root, games, self.token)
        self.assertEqual(len(check.duplicates), 1)
        self.assertEqual(set(check.duplicates[0]), {"Roms/GG/A.gg", "Roms/MS/duplicate.sms"})
        self.assertEqual(len(check.findings["disc"]), 2)
        self.assertEqual(len(check.findings["check_zip_broken"]), 2)
        self.assertEqual(len(check.findings["check_invalid"]), 2)
        self.assertEqual(len(check.findings["missing_art"]), len(games) - 1)
        self.assertEqual(set(check.findings["unlinked"]), {
            "Roms/GG/unmatched.srm", "RetroArch/.retroarch/states/absent.state"})
        self.assertEqual(library.scan(self.root), games)
        cancel = Event()
        with self.assertRaises(ops.Cancelled):
            ops.diagnose(self.root, games, self.token, cancel, lambda *_: cancel.set())

    def test_migration_copies_hidden_folders_and_rejects_existing_destinations(self):
        self.write(".system/.settings", b"settings")
        self.write(".config/empty.txt", b"")
        (self.root / ".config/empty").mkdir()
        self.assertEqual(self.migrate(), 6)
        for entry in self.root.rglob("*"):
            copy = self.target / entry.relative_to(self.root)
            if entry.is_file():
                self.assertEqual(entry.read_bytes(), copy.read_bytes())
                self.assertEqual(entry.stat().st_mtime_ns, copy.stat().st_mtime_ns)
            else:
                self.assertTrue(copy.is_dir())
        self.assertEqual(library.scan(self.target), self.games)
        with self.assertRaises(transfer.TransferError) as caught:
            self.migrate()
        self.assertEqual(caught.exception.code, "nonempty")
        for dest in (self.pc, self.root, self.root / "Emus"):
            with self.assertRaises(transfer.TransferError) as caught:
                ops.migrate(self.root, dest, self.token)
            self.assertEqual(caught.exception.code, "unsafe")

    def test_migration_never_publishes_bad_incomplete_or_changed_copy(self):
        with patch.object(transfer, "_digest", return_value="tampered"):
            with self.assertRaises(transfer.TransferError) as caught:
                self.migrate()
            self.assertEqual(caught.exception.code, "corrupt")
        self.assertFalse(list(self.target.iterdir()))
        cancel = Event()
        with self.assertRaises(ops.Cancelled):
            self.migrate(cancel=cancel, progress=lambda *_: cancel.set())
        self.assertFalse(list(self.target.iterdir()))
        with self.assertRaises(transfer.TransferError) as caught:
            self.migrate(progress=lambda *_: self.write(".new", b"x"))
        self.assertEqual(caught.exception.code, "changed")
        self.assertFalse(list(self.target.iterdir()))
        self.assertEqual(library.scan(self.root), self.games)

    def test_migration_keeps_concurrent_file(self):
        def collision(*_):
            (self.target / "Emus").write_bytes(b"external")

        with self.assertRaises(transfer.TransferError):
            self.migrate(progress=collision)
        self.assertEqual((self.target / "Emus").read_bytes(), b"external")
        self.assertEqual(len(list(self.target.iterdir())), 1)

    def test_interrupted_publish_cannot_be_detected_as_a_complete_card(self):
        rename = Path.rename

        def interrupt(path, dest):
            if dest == self.target / "RetroArch":
                raise OSError("copy interrupted")
            return rename(path, dest)

        with patch.object(Path, "rename", interrupt), self.assertRaises(transfer.TransferError) as caught:
            self.migrate()
        self.assertEqual(caught.exception.code, "partial")
        self.assertFalse((self.target / "Roms").exists())
        self.assertFalse(library.is_card(self.target))
        self.assertEqual(library.scan(self.root), self.games)


class StorageWidgets(Fixture):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def wait(self, dialog):
        end = time.monotonic() + 6
        while dialog.running is not None:
            if time.monotonic() > end:
                self.fail("Storage task timed out")
            loop = QEventLoop()
            QTimer.singleShot(10, loop.quit)
            loop.exec()

    def test_ui_requires_review_then_publishes_normal_pc_backups(self):
        dialog = StorageDialog(self.root, self.games, "ko", needed=1)
        dialog.vault = self.vault
        self.wait(dialog)
        dialog.tree.topLevelItem(0).setCheckState(0, Qt.Checked)
        with patch("trimui.storage.Panel.exec", return_value=0):
            dialog.review.click()
        self.assertFalse(dialog.changed)
        self.assertFalse(self.vault.exists())
        with patch("trimui.storage.Panel.exec", return_value=1), patch("trimui.storage.message"):
            dialog.review.click()
            self.wait(dialog)
        self.assertTrue(dialog.changed)
        self.assertEqual(len(library.scan(self.root)), 2)
        self.assertEqual(len(transfer.backups(self.vault)), 1)

    def test_ui_migration_requires_confirmation_leaves_original_untouched(self):
        dialog = StorageDialog(self.root, self.games, "es")
        self.wait(dialog)
        self.enterContext(patch("trimui.storage.QFileDialog.getExistingDirectory", return_value=str(self.target)))
        with patch("trimui.storage.Panel.exec", return_value=0):
            dialog._copy()
        self.assertFalse(list(self.target.iterdir()))
        with patch("trimui.storage.Panel.exec", return_value=1), patch("trimui.storage.message"):
            dialog._copy()
            self.wait(dialog)
        self.assertFalse(dialog.changed)
        self.assertEqual(library.scan(self.target), self.games)
        self.assertEqual(library.scan(self.root), self.games)
        dialog.close()

    def test_languages_filter_diagnostics_and_shortfall(self):
        for texts in TEXT.values():
            self.assertEqual(len(texts), len(LANGUAGES))
            fields = [set(f for _, f, *_ in Formatter().parse(t) if f) for t in texts]
            self.assertEqual(len(set(map(frozenset, fields))), 1)
        for lang in LANGUAGES:
            dialog = StorageDialog(self.root, self.games, lang, needed=9, favorites=[self.games[0]])
            dialog.setAttribute(Qt.WA_DontShowOnScreen)
            dialog.show()
            self.wait(dialog)
            self.assertEqual(dialog.tree.topLevelItemCount(), 2)
            dialog.tree.topLevelItem(0).setCheckState(0, Qt.Checked)
            self.assertFalse(dialog.review.isEnabled())
            dialog.sort.setCurrentIndex(2)
            dialog.search.setText("Roms/MS")
            self.assertEqual(sum(dialog.tree.topLevelItem(i).isHidden() for i in range(2)), 1)
            for i in range(2):
                dialog.tree.topLevelItem(i).setCheckState(0, Qt.Checked)
            self.assertTrue(dialog.review.isEnabled())
            self.assertEqual(dialog.chosen, 11)
            dialog.clear.click()
            self.assertFalse(dialog.review.isEnabled())
            dialog.group.button(1).click()
            dialog._scan()
            self.wait(dialog)
            self.assertEqual(dialog.findings.count(), 3)
            dialog.group.button(2).click()
            self.assertEqual(dialog.pages.currentIndex(), 2)
            self.assertFalse(dialog.changed)
            dialog.close()
