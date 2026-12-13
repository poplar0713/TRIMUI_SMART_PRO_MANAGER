"""Exercise game organization, observation dates and incremental recovery offline."""
from dataclasses import replace
from datetime import date, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from trimui import library, personal, snapshots, transfer
from trimui.activity import Activity, Record


class PersonalTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        pc = Path(tmp.name)
        self.root = pc / "card"
        self.vault = pc / "backup"
        self.save = self.root / "RetroArch/.retroarch/saves/Test.srm"
        self.rom = self.root / "Roms/GBA/Test.gba"
        self.save.parent.mkdir(parents=True)
        self.rom.parent.mkdir(parents=True)
        (self.root / "Emus").mkdir()
        self.rom.write_bytes(b"game")
        self.save.write_bytes(b"original")
        self.token = transfer.card_token(self.root)
        self.games = library.scan(self.root)
        self.game = self.games[0]
        self.history = Activity((Record(self.game, 3600),))
        self.data = personal.LibraryData(pc / "activity", self.token)

    def test_stock_rows_are_lexical_and_read_only(self):
        f = self.root / "Roms/favourite2.json"
        content = ('{"rompath":"/mnt/SDCARD/Emus/GBA/../../roms/GBA/test.gba"}\n'
                   'broken\n{"rompath":"../../Roms/GBA/test.gba"}\n{"rompath":7}')
        f.write_text(content)
        self.assertEqual(personal.stock_stars(self.root, self.games), {self.game.rom})
        self.assertEqual(f.read_text(), content)

    def test_name_membership_and_memo_survive_archive(self):
        rom = self.game.rom
        self.data.load(self.history, {}, set())
        note = personal.Note("별", "3단계", 4, True, True)
        self.data.change_group("", "across")
        self.data.edit(rom, note, {"across"})
        self.data.change_group("across", "모음")
        self.assertEqual(self.data.load(Activity(()), {}, set()).groups, {"모음": set()})
        fresh = self.data.load(self.history, {}, set())
        self.assertEqual(fresh.groups, {"모음": {rom}})
        self.assertEqual(fresh.notes[rom], note)
        self.assertTrue(fresh.starred(rom))
        self.data.members("모음", set(), {rom})
        self.assertFalse(self.data.load(self.history, {}, set()).groups["모음"])
        self.data.members("모음", {rom}, set())
        self.data.change_group("모음", None)
        self.assertFalse(self.data.load(self.history, {}, set()).groups)
        self.assertTrue(self.rom.is_file())

    def test_first_scan_reset_and_repeat_do_not_inflate_trends(self):
        rom = self.game.rom
        today = date(2026, 12, 13)
        self.data.load(self.history, {rom: 6}, set(), today)
        for seconds in (3700, 3800, 3800, None, 5, 3800):
            history = Activity((Record(self.game, seconds),))
            shelf = self.data.load(history, {rom: 7}, set(), today)
        self.assertEqual(shelf.period(self.games, 7, today), {rom: (200, 1)})
        self.assertFalse(shelf.period(self.games, 7, today + timedelta(days=7)))
        self.assertTrue(shelf.period(self.games, 30, today + timedelta(days=7)))

    def capture(self):
        return snapshots.capture(self.root, self.token, self.games, self.vault)

    def versions(self):
        return snapshots.versions(self.vault, self.token)

    def recover(self, v):
        snapshots.restore(self.root, self.token, self.vault, v)

    def test_only_changed_files_versioned_and_verified_restore(self):
        self.assertEqual(self.capture(), 1)
        self.assertEqual(self.capture(), 0)
        self.save.write_bytes(b"different")
        self.assertEqual(self.capture(), 1)
        latest, first = self.versions()
        self.recover(first)
        self.assertEqual(self.save.read_bytes(), b"original")
        previous = transfer.backups(self.vault)
        self.assertEqual(len(previous), 1)
        self.assertEqual((previous[0].root / latest.name).read_bytes(), b"different")
        self.assertEqual(self.capture(), 1)
        self.assertEqual(len(self.versions()), 3)
        base = snapshots.location(self.vault, self.token)
        self.assertEqual(len(list((base / "objects").iterdir())), 2)
        snapshots._object(base, latest.digest).write_bytes(b"tampered")
        with self.assertRaises(transfer.TransferError):
            self.recover(latest)
        self.assertEqual(self.save.read_bytes(), b"original")

    def test_shared_export_never_replaces(self):
        self.games = [replace(self.game, shared=self.game.saves)]
        self.capture()
        v, = self.versions()
        with self.assertRaises(transfer.TransferError):
            self.recover(v)
        dest = self.vault / "export.srm"
        snapshots.export(self.root, self.token, self.vault, v, dest)
        self.assertEqual(dest.read_bytes(), b"original")
        dest.write_bytes(b"protected")
        with self.assertRaises(transfer.TransferError):
            snapshots.export(self.root, self.token, self.vault, v, dest)
        self.assertEqual(dest.read_bytes(), b"protected")

    def test_mismatched_game_unsafe_backup_and_stale_card(self):
        self.capture()
        v, = self.versions()
        self.rom.write_bytes(b"other game")
        with self.assertRaises(transfer.TransferError):
            self.recover(v)
        with self.assertRaises(transfer.TransferError):
            self.recover(replace(v, name="../malicious.sav"))
        with self.assertRaises(transfer.TransferError):
            snapshots.capture(self.root, self.token, self.games, self.root / "backup")
        with self.assertRaises(transfer.TransferError):
            snapshots.capture(self.root, (), self.games, self.vault)
        self.assertFalse((self.root / "backup").exists())

    def test_failed_copy_leaves_no_revision(self):
        self.capture()
        self.save.write_bytes(b"newer")
        with patch.object(transfer, "_copy", side_effect=OSError):
            with self.assertRaises(OSError):
                self.capture()
        self.assertEqual(len(self.versions()), 1)
        self.assertEqual(self.save.read_bytes(), b"newer")

    def test_changed_ownership_retains_recoverable_version_without_recopying(self):
        base = snapshots.location(self.vault, self.token)
        base.mkdir(parents=True)
        (base / "history.db").touch()
        self.assertEqual(self.versions(), [])
        self.games = [replace(self.game, shared=self.game.saves)]
        self.assertEqual(self.capture(), 1)
        self.games = [self.game]
        self.assertEqual(self.capture(), 1)
        self.rom.write_bytes(b"changed")
        self.assertEqual(self.capture(), 1)
        self.assertEqual(len(list((base / "objects").iterdir())), 1)
        self.assertFalse(self.versions()[0].shared)
        self.recover(self.versions()[0])
