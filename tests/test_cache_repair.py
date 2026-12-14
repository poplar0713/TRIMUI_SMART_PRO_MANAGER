"""Synthetic stock cards only. No installed games, settings or network needed."""
from contextlib import closing
from dataclasses import replace
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
from threading import Event
import unittest
from unittest.mock import patch

from trimui import cache_repair as cache, library, list_files as files, transfer


class CacheRepairTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.pc = Path(temp.name)
        self.card = self.pc / "card"
        self.vault = self.pc / "vault"
        for rel in ("Roms/PSP", "Imgs/PSP", "Emus/PPSSPP"):
            (self.card / rel).mkdir(parents=True)
        (self.card / "Emus/PPSSPP/config.json").write_text(
            '{"rompath":"../../Roms/PSP","imgpath":"../../Imgs/PSP"}', encoding="utf8")
        self.rom = "Roms/PSP/Moon's Rise.iso"
        self.art = "Imgs/PSP/Moon's Rise.jpg"
        self.other = "Roms/PSP/구름.cso"
        for path in (self.rom, self.art, self.other, "Roms/PSP/Blue.iso"):
            (self.card / path).write_bytes(b"fixture")
        self.token = transfer.card_token(self.card)
        self.db = self.card / "Roms/PSP/PSP_cache7.db"
        with closing(sqlite3.connect(self.db)) as conn, conn:
            conn.execute("""CREATE TABLE PSP_roms (id INTEGER PRIMARY KEY AUTOINCREMENT,
                disp TEXT NOT NULL,path TEXT NOT NULL,imgpath TEXT NOT NULL,type INTEGER DEFAULT 0,
                ppath TEXT NOT NULL,pinyin TEXT NOT NULL,cpinyin TEXT NOT NULL,opinyin TEXT NOT NULL)""")
            conn.executemany("INSERT INTO PSP_roms VALUES(NULL,?,?,'',?,'.','a','b','c')",
                             [("My alias", "/mnt/SDCARD/Roms/PSP/BLUE.iso", 0),
                              ("Orphan", "/mnt/SDCARD/Emus/PPSSPP/../../Roms/PSP/old.iso", 0),
                              ("Folder", ".", 1)])
        self.old = self.db.read_bytes()
        self.games = library.scan(self.card)

    def inspect(self, **kwargs):
        return cache.inspect(self.card, self.token, "PSP", self.games, **kwargs)

    def repair(self, report, selected=None, **kwargs):
        return cache.repair(self.card, self.token, self.vault, report, selected, **kwargs)

    def rows(self, raw):
        with files._stock_db(raw, "PSP") as (db, table):
            return db.execute(f"SELECT * FROM {table} ORDER BY id").fetchall()

    def test_path_membership_not_alias_or_row_count_and_selective_add(self):
        report = self.inspect()
        self.assertEqual(report.status, "ok")
        self.assertEqual({g.rom for g in report.missing}, {self.rom, self.other})
        self.assertEqual(self.db.read_bytes(), self.old)
        self.assertFalse(self.vault.exists())
        backup = self.repair(report, [self.rom])
        self.assertTrue(backup.is_relative_to(self.vault))
        self.assertEqual(backup.read_bytes(), self.old)
        changed = self.db.read_bytes()
        rows = self.rows(changed)
        self.assertEqual(rows[:-1], self.rows(self.old))
        title = Path(self.rom).stem
        prefix = "/mnt/SDCARD/Emus/PPSSPP/../../"
        self.assertEqual(rows[-1], (4, title, prefix + self.rom, prefix + self.art, 0, ".",
                                    title, title, title))
        self.assertEqual([g.rom for g in self.inspect().missing], [self.other])
        self.assertEqual((self.card / self.rom).read_bytes(), b"fixture")
        with self.assertRaises(transfer.TransferError):
            self.repair(report)
        self.assertEqual(self.db.read_bytes(), changed)

    def test_empty_stock_table_works_without_a_template_row(self):
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("DELETE FROM PSP_roms")
        old = self.db.read_bytes()
        report = self.inspect()
        self.assertEqual(len(report.missing), 3)
        backup = self.repair(report)
        self.assertEqual(backup.read_bytes(), old)
        self.assertFalse(self.inspect().missing)
        names = files.read_names(self.card, self.token, "PSP", [self.other])
        self.assertEqual(names.names, {self.other: "구름"})

    def test_subset_status_and_registered_games_do_not_need_per_file_io(self):
        games = [g for g in self.games if g.rom.endswith("Blue.iso")]
        with patch.object(cache, "_plan", side_effect=AssertionError):
            report = cache.inspect(self.card, self.token, "PSP", games)
        self.assertEqual(report.status, "ok")
        self.assertFalse(report.missing)
        with self.assertRaises(transfer.TransferError):
            self.repair(report)
        self.assertFalse(self.vault.exists())

    def test_missing_invalid_busy_or_unrecognized_cache_is_never_generated(self):
        self.db.unlink()
        report = self.inspect()
        self.assertEqual(report.status, "no_cache")
        with self.assertRaises(transfer.TransferError):
            self.repair(report)
        self.assertFalse(self.db.exists())
        self.db.write_bytes(b"not SQLite")
        self.assertEqual(self.inspect().status, "unsupported")
        self.db.write_bytes(self.old)
        sidecar = Path(str(self.db) + "-wal")
        sidecar.touch()
        self.assertEqual(self.inspect().status, "unsupported")
        sidecar.unlink()
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("UPDATE PSP_roms SET path=? WHERE id=1", (b"not text",))
        self.assertEqual(self.inspect().status, "unsupported")
        self.db.write_bytes(self.old)
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("CREATE TRIGGER extra AFTER INSERT ON PSP_roms BEGIN SELECT 1; END")
        report = self.inspect()
        self.assertEqual(report.status, "unsupported")
        with self.assertRaises(transfer.TransferError):
            self.repair(report)
        self.assertFalse(self.vault.exists())

    def test_reject_unsafe_or_unreviewed_games(self):
        (self.card / "Roms/PSP/Folder").mkdir()
        (self.card / "Roms/PSP/Folder/test.iso").write_bytes(b"test")
        self.games = library.scan(self.card)
        self.games.append(replace(self.games[0], rom="Roms/PSP/../traversal.iso"))
        report = self.inspect()
        self.assertEqual(len(report.unsupported), 2)
        for selection in ([], ["Roms/PSP/Blue.iso"], ["Roms/PSP/Folder/test.iso"], ["../outside.iso"]):
            with self.assertRaises(transfer.TransferError):
                self.repair(report, selection)
        self.assertFalse(self.vault.exists())
        self.assertEqual(self.db.read_bytes(), self.old)

    def test_lookalike_column_names_with_incompatible_types_are_not_editable(self):
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("DROP TABLE PSP_roms")
            db.execute("""CREATE TABLE PSP_roms (id INTEGER PRIMARY KEY,
                disp BLOB, path TEXT, imgpath TEXT, type INTEGER, ppath TEXT,
                pinyin TEXT, cpinyin TEXT, opinyin TEXT)""")
        self.assertEqual(self.inspect().status, "unsupported")
        self.assertFalse(self.vault.exists())

    def test_replaced_rom_replaced_card_wrong_vault_and_pending_journal(self):
        report = self.inspect()
        with self.assertRaises(transfer.TransferError):
            cache.repair(self.card, (), self.vault, report)
        with self.assertRaises(transfer.TransferError):
            cache.repair(self.card, self.token, self.card / "Backups", report)
        with self.assertRaises(transfer.TransferError):
            self.repair(replace(report, _token=()))
        (self.card / self.rom).write_bytes(b"replacement")
        with self.assertRaises(transfer.TransferError):
            self.repair(report)
        Path(str(self.db) + "-journal").touch()
        with self.assertRaises(transfer.TransferError):
            self.repair(report, [self.other])
        self.assertFalse(self.vault.exists())
        self.assertEqual(self.db.read_bytes(), self.old)

    def test_backup_failure_or_cancel_never_writes_card(self):
        report = self.inspect()
        with patch.object(files, "write_new", side_effect=OSError):
            with self.assertRaises(transfer.TransferError):
                self.repair(report)
        with patch.object(files, "write_new", side_effect=lambda root, p, raw: p.write_bytes(b"truncated")):
            with self.assertRaises(transfer.TransferError) as err:
                self.repair(report)
            self.assertEqual(err.exception.code, "corrupt")
        cancel = Event()
        cancel.set()
        with self.assertRaises(transfer.TransferError) as err:
            self.inspect(cancel=cancel)
        self.assertEqual(err.exception.code, "cancelled")
        self.assertEqual(self.db.read_bytes(), self.old)

    def test_cancel_after_backup_precedes_swap(self):
        cancel = Event()
        original = files._backup_cache

        def stop(*args):
            backup = original(*args)
            cancel.set()
            return backup

        with patch.object(files, "_backup_cache", side_effect=stop):
            with self.assertRaises(transfer.TransferError) as err:
                self.repair(self.inspect(), cancel=cancel)
        self.assertEqual(err.exception.code, "cancelled")
        self.assertEqual(self.db.read_bytes(), self.old)
        self.assertEqual(next(self.vault.rglob("*.db")).read_bytes(), self.old)

    def test_late_external_change_not_overwritten_and_failed_stage_cleaned(self):
        original = files._backup_cache

        def changed(*args):
            backup = original(*args)
            self.db.write_bytes(b"changed by another writer")
            return backup

        with patch.object(files, "_backup_cache", side_effect=changed):
            with self.assertRaises(transfer.TransferError) as err:
                self.repair(self.inspect())
        self.assertEqual(err.exception.code, "changed")
        self.assertEqual(self.db.read_bytes(), b"changed by another writer")
        self.assertFalse(list(self.db.parent.glob(".trimui-list-*")))
        self.assertEqual(next(self.vault.rglob("*.db")).read_bytes(), self.old)

    def test_backup_tampered_before_commit_aborts(self):
        original = files._backup_cache

        def changed(*args):
            backup = original(*args)
            backup.write_bytes(b"invalid")
            return backup

        with patch.object(files, "_backup_cache", side_effect=changed):
            with self.assertRaises(transfer.TransferError) as err:
                self.repair(self.inspect())
        self.assertEqual(err.exception.code, "corrupt")
        self.assertEqual(self.db.read_bytes(), self.old)

    def test_shared_write_lock_and_atomic_replace_failure(self):
        report = self.inspect()
        with files._CACHE_WRITE, self.assertRaises(transfer.TransferError):
            self.repair(report)
        with patch.object(files.os, "replace", side_effect=OSError):
            with self.assertRaises(transfer.TransferError):
                self.repair(report)
        self.assertFalse(list(self.db.parent.glob(".trimui-list-*")))
        self.assertEqual(self.db.read_bytes(), self.old)
        self.assertEqual(next(self.vault.rglob("*.db")).read_bytes(), self.old)

    def test_post_write_read_failure_rolls_back_only_our_own_bytes(self):
        digest = transfer._digest
        failure = [False]

        def fail_once(path):
            if path == self.db and not failure[0] and path.read_bytes() != self.old:
                failure[0] = True
                raise OSError
            return digest(path)

        with patch.object(transfer, "_digest", side_effect=fail_once):
            with self.assertRaises(transfer.TransferError) as err:
                self.repair(self.inspect())
        self.assertTrue(failure[0])
        self.assertEqual(err.exception.code, "corrupt")
        self.assertEqual(self.db.read_bytes(), self.old)
        self.assertEqual(next(self.vault.rglob("*.db")).read_bytes(), self.old)

    def test_post_write_external_change_is_not_rolled_back(self):
        stage = files._stage

        def external_edit(*args):
            stage(*args)
            self.db.write_bytes(b"new external data")

        with patch.object(files, "_stage", side_effect=external_edit):
            with self.assertRaises(transfer.TransferError) as err:
                self.repair(self.inspect())
        self.assertEqual(err.exception.code, "partial")
        self.assertEqual(self.db.read_bytes(), b"new external data")
        self.assertEqual(Path(err.exception.detail).read_bytes(), self.old)
