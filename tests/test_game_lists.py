"""No real card, settings or game content is used by the list tests."""
import csv
from dataclasses import replace
from datetime import datetime
from io import StringIO
import os
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QEvent, QEventLoop, QTimer
from PySide6.QtWidgets import QWidget
from main import application

from trimui import activity, library, list_files as files, personal, transfer
from trimui.game_lists import GameLists, HELP
from trimui.grid import Entry
from trimui.i18n import LANGUAGES, translator


class GameListsTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.pc = Path(temp.name)
        self.root = self.pc / "card"
        self.vault = self.pc / "vault"
        for folder in ("Roms/GBA", "Emus", "Imgs"):
            (self.root / folder).mkdir(parents=True)
        self.rom = "Roms/GBA/a.gba"
        self.b = "Roms/GBA/b.gba"
        for rom in (self.rom, self.b):
            (self.root / rom).write_bytes(b"game")
        self.token = transfer.card_token(self.root)
        self.cache = self.root / "Roms/GBA/GBA_cache7.db"
        db = sqlite3.connect(self.cache)
        with db:
            db.execute("""CREATE TABLE GBA_roms (id INTEGER PRIMARY KEY AUTOINCREMENT,
                disp TEXT NOT NULL,path TEXT NOT NULL,imgpath TEXT NOT NULL,type INTEGER DEFAULT 0,
                ppath TEXT NOT NULL,pinyin TEXT NOT NULL,cpinyin TEXT NOT NULL,opinyin TEXT NOT NULL)""")
            db.executemany("INSERT INTO GBA_roms VALUES(NULL,?,?, '', ?, '.', 'sort', 'orig', 'keep')",
                [("Title (Korea) (Rev A)", "/mnt/SDCARD/Emus/GBA/../../" + self.rom, 0),
                 ("Second", "/mnt/SDCARD/" + self.b, 0),
                 ("folder", ".", 1)])
        db.close()
        self.prev = self.cache.read_bytes()
        self.snapshot = self.read()

    def read(self):
        return files.read_names(self.root, self.token, "GBA", [self.rom, self.b])

    def update(self, name="한글 제목"):
        return files.update_names(self.root, self.token, self.vault, self.snapshot, {self.rom: name})

    def test_review_matches_korean_only_and_verified_undo(self):
        self.assertEqual(2, len(self.snapshot.names))
        self.assertEqual(self.prev, self.cache.read_bytes())
        self.assertEqual("Title", files.clean_title(self.snapshot.names[self.rom]))
        self.assertEqual("Title (Disc 2)", files.clean_title("Title (Disc 2) (USA, Europe) [!]"))
        backup = self.update()
        self.assertEqual(backup.read_bytes(), self.prev)
        edited = self.read()
        self.assertEqual(edited.names, {self.rom: "한글 제목", self.b: "Second"})
        with files._stock_db(self.cache.read_bytes(), "GBA") as (db, table):
            self.assertEqual(db.execute(f"SELECT pinyin,cpinyin,opinyin FROM {table} WHERE id=1").fetchone(),
                             ("sort", "orig", "keep"))
            self.assertEqual(db.execute(f"SELECT disp FROM {table} WHERE type=1").fetchone()[0], "folder")
        before = files.previous_names(self.root, self.token, self.vault, edited)
        files.update_names(self.root, self.token, self.vault, edited, before)
        self.assertEqual(self.read().names, self.snapshot.names)
        self.assertEqual((self.root / self.rom).read_bytes(), b"game")

    def test_modified_cache_unexpected_schema_and_sidecars_are_blocked(self):
        sidecar = self.cache.with_name(self.cache.name + "-wal")
        sidecar.write_bytes(b"pending")
        with self.assertRaises(transfer.TransferError):
            self.update()
        sidecar.unlink()
        db = sqlite3.connect(self.cache)
        db.execute("CREATE TRIGGER new AFTER UPDATE ON GBA_roms BEGIN SELECT 1; END")
        db.close()
        changed = self.cache.read_bytes()
        with self.assertRaises(ValueError):
            self.read()
        with self.assertRaises(transfer.TransferError):
            self.update()
        self.assertEqual(changed, self.cache.read_bytes())

    def test_backup_before_write_and_failure_preserves_source(self):
        with patch("trimui.list_files.os.replace", side_effect=OSError):
            with self.assertRaises(transfer.TransferError):
                self.update()
        self.assertEqual(self.prev, self.cache.read_bytes())
        self.assertFalse(list(self.cache.parent.glob(".trimui-list-*.tmp")))
        self.assertEqual(self.prev, next(self.vault.rglob("*.db")).read_bytes())

    def test_invalid_card_paths_and_missing_rom(self):
        for name in (" ", "bad\x01", "가"*110):
            with self.assertRaises(ValueError):
                self.update(name)
        with self.assertRaises(transfer.TransferError):
            files.update_names(self.root, self.token, self.root, self.snapshot, {self.rom:"Name"})
        with self.assertRaises(transfer.TransferError):
            files.read_names(self.root, (), "GBA", [self.rom])
        with self.assertRaises(ValueError):
            files.read_names(self.root, self.token, "../../GBA", [self.rom])
        (self.root / self.rom).unlink()
        with self.assertRaises(transfer.TransferError):
            self.update()
        self.assertEqual(self.cache.read_bytes(), self.prev)

    def test_restore_refuses_untrusted_backup(self):
        backup = self.update()
        backup.write_bytes(b"bad")
        with self.assertRaises(transfer.TransferError):
            files.previous_names(self.root, self.token, self.vault, self.read())

    def test_xml_matches_only_known_entries_and_rejects_unsafe_input(self):
        out = self.pc / "gamelist.xml"
        out.write_bytes(files.export_xml({self.rom: "A&B", self.b: "게임"}, "GBA"))
        self.assertEqual(files.import_xml(out, "GBA", [self.rom]), ({self.rom: "A&B"}, 1))
        out.write_text('<!DOCTYPE gameList><gameList/>')
        with self.assertRaises(ValueError):
            files.import_xml(out, "GBA", [self.rom])
        out.write_text('<gameList><game><path>../a.gba</path><name>X</name></game></gameList>')
        with self.assertRaises(transfer.TransferError):
            files.import_xml(out, "GBA", [self.rom])

    def test_csv_html_and_new_pc_file_only(self):
        raw = files.export_catalog(["A","B"], [[' =1+1','별,별']])
        self.assertEqual(list(csv.reader(StringIO(raw.decode("utf-8-sig"))))[1], ["' =1+1", "별,별"])
        web = files.export_catalog(["Name"], [["<script>"]], True, "ar").decode()
        self.assertNotIn("<script>", web)
        self.assertIn("&lt;script&gt;", web)
        self.assertIn('dir="rtl"', web)
        dest = self.pc / "list.csv"
        self.assertEqual(files.write_new(self.root, dest, raw).read_bytes(), raw)
        with self.assertRaises(transfer.TransferError):
            files.write_new(self.root, dest, b"")
        with self.assertRaises(transfer.TransferError):
            files.write_new(self.root, self.root / "list.csv", raw)

    def test_group_round_trip_no_filenames_no_duplicates(self):
        f = self.pc / "collection.json"
        f.write_bytes(files.export_group("My group", [self.rom, self.b]))
        self.assertNotIn(self.rom.encode(), f.read_bytes())
        name, games, missed = files.import_group(f, [self.b])
        self.assertEqual((name, games, missed), ("My group", {self.b}, 1))
        data = personal.LibraryData(self.pc, self.token)
        history = activity.Activity(tuple(activity.Record(g) for g in library.scan(self.root)))
        data.load(history, {}, set())
        files.save_group(data, name, games)
        with self.assertRaises(sqlite3.IntegrityError):
            files.save_group(data, name, {self.rom})
        self.assertEqual(data.load(history, {}, set()).groups[name], {self.b})

    def test_widgets_and_locales(self):
        app = application()
        manager = QWidget()
        manager.root, manager.token, manager.vault = self.root, self.token, self.vault
        manager.games = [Entry(game, self.root) for game in library.scan(self.root)]
        manager.history = activity.Activity(tuple(
            activity.Record(e.game, 64, datetime(2026, 1, 1)) for e in manager.games))
        manager.shelf = personal.Shelf(groups={"Group": {self.rom}})
        manager.data = None
        manager.browser = SimpleNamespace(metadata={"GBA": SimpleNamespace(engine="mGBA")})
        self.assertEqual(HELP.keys(), LANGUAGES.keys())
        for lang in LANGUAGES:
            manager.lang, manager.t = lang, translator(lang)
            dialog = GameLists(manager)
            self.assertEqual(len(dialog.rows), 2)
            self.assertEqual(dialog.rows[0][3], "00:01:04")
            self.assertEqual(dialog.members.count(), 1)
            dialog.deleteLater()
        manager.lang, manager.t = "ko", translator("ko")
        game = next(e.game for e in manager.games if e.game.rom == self.rom)
        dialog = GameLists(manager, game)
        deadline = time.monotonic() + 5
        while dialog.busy and time.monotonic() < deadline:
            loop = QEventLoop()
            QTimer.singleShot(10, loop.quit)
            loop.exec()
        self.assertFalse(dialog.busy)
        self.assertEqual(dialog._rom(), self.rom)
        dialog.trim.click()
        self.assertEqual(dialog.edits, {self.rom: "Title"})
        self.assertEqual(self.cache.read_bytes(), self.prev)
        dialog.discard.click()
        self.assertEqual(dialog.edits, {})
        dialog.reject()
        app.sendPostedEvents(None, QEvent.DeferredDelete)
        app.processEvents()
        manager.close()
