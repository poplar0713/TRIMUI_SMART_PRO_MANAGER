"""Synthetic launcher/RetroArch/PPSSPP records, isolated from live drives."""

from datetime import datetime
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from trimui.activity import read_activity
from trimui.library import scan


class ActivityTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.card = Path(tmp.name) / "SD"
        self.card.mkdir()
        for directory in ("Emus", "Roms", "Imgs"):
            (self.card / directory).mkdir()
        self.game = "Roms/GBA/Harbor.gba"
        self.other = "Roms/SFC/Cloud.sfc"
        self.put(self.game)
        self.put(self.other)

    def put(self, path, data=""):
        dest = self.card / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(data, bytes):
            dest.write_bytes(data)
        else:
            dest.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")
        return dest

    def log(self, name, elapsed, last="2024-01-20 13:45:11"):
        self.put(f"RetroArch/.retroarch/playlists/logs/{name}.lrtl",
                 {"version": "1.0", "runtime": elapsed, "last_played": last})

    def read(self):
        output = read_activity(self.card, scan(self.card))
        self.stats = {r.game.rom: r for r in output.records}
        return output

    def test_card_without_logs_has_no_fabricated_history(self):
        self.read()
        for rec in self.stats.values():
            self.assertIsNone(rec.seconds)
            self.assertIsNone(rec.last_played)
            self.assertIsNone(rec.recent_rank)
            self.assertEqual(rec.launches, 0)

    def test_stock_order_duplicates_bad_line_and_app_rows(self):
        rom = "/mnt/SDCARD/Emus/GBA/../../Roms/GBA/Harbor.gba"
        self.put("Roms/recentlist.json", b'\xef\xbb\xbf' + b'\n'.join((
            b'{"type":3,"label":"USB"}',
            b'{"type":3,"label":"\xff","rompath":"Roms/SFC/Cloud.sfc"}',
            json.dumps({"type": 23, "rompath": rom, "label": "Moon Harbor"}).encode(),
            b'{broken',
            b'{"rompath":"/mnt/SDCARD/Roms/SFC/Missing.sfc"}',
            b'{"rompath":"roms/sfc/cloud.SFC"}',
            json.dumps({"rompath": self.game, "label": "Older Title"}).encode(),
        )))
        output = self.read()
        self.assertEqual(output.stock_order, (self.game, "Roms/SFC/Missing.sfc", self.other, self.game))
        self.assertEqual(output.skipped, 1)
        self.assertEqual(self.stats[self.game].launches, 2)
        self.assertEqual(self.stats[self.game].label, "Moon Harbor")
        self.assertEqual(self.stats[self.game].recent_rank, 0)
        self.assertEqual(self.stats[self.game].source, "stock")
        self.assertEqual(self.stats[self.other].recent_rank, 1)

    def test_emulator_history_adds_missing_games_without_extra_launches(self):
        a, b = "Roms/PSP/Bloom.iso", "Roms/PSP/Star.iso"
        self.put(a)
        self.put(b)
        self.put("Roms/recentlist.json", [{"rompath": a}, {"rompath": self.game}])
        self.put("RetroArch/content_history.lpl", {"items": [
            {"path": self.other}, {"path": self.other}, {"path": self.game},
        ]})
        self.put(".config/ppsspp/PSP/SYSTEM/ppsspp.ini",
                 f"[General]\nFileName0={b}\n[Recent]\nFileName10 = {b}\n"
                 f"FileName1 = /mnt/SDCARD/{a}\n[Other]\nFileName0 = Roms/PSP/Ghost.iso")
        output = self.read()
        self.assertEqual(output.ppsspp_order, (a, b))
        self.assertEqual(output.retroarch_order, (self.other, self.game))
        self.assertEqual(self.stats[self.game].launches, 1)
        self.assertEqual(self.stats[self.other].launches, 0)
        self.assertEqual(self.stats[a].source, "stock")
        self.assertEqual(self.stats[b].source, "ppsspp")
        self.assertEqual(self.stats[self.other].source, "retroarch")
        self.assertEqual(self.stats[self.other].recent_rank, 2)

    def test_runtime_preserves_zero_hours_and_discards_bad_clocks(self):
        self.log("Core/Harbor", "104:09:02", "1970-01-05 11:23:45")
        self.log("Core/Cloud", "0:00:00")
        result = self.read()
        self.assertEqual(self.stats[self.game].seconds, 104 * 3600 + 9 * 60 + 2)
        self.assertIsNone(self.stats[self.game].last_played)
        self.assertIsNone(self.stats[self.game].recent_rank)
        self.assertEqual(result.invalid_dates, 1)
        self.assertEqual(self.stats[self.other].seconds, 0)
        self.assertEqual(self.stats[self.other].last_played, datetime(2024, 1, 20, 13, 45, 11))
        self.assertEqual(self.stats[self.other].source, "runtime")

    def test_aggregate_not_added_to_per_core_logs(self):
        self.log("One/Harbor", "0:01:20")
        self.log("Two/Harbor", "0:00:10")
        self.log("Harbor", "0:01:30")
        self.log("One/Cloud", "0:10:00")
        self.log("Two/Cloud", "0:02:30", "2024-02-01 12:30:00")
        self.read()
        self.assertEqual(self.stats[self.game].seconds, 90)
        self.assertEqual(self.stats[self.other].seconds, 750)
        self.assertEqual(self.stats[self.other].last_played, datetime(2024, 2, 1, 12, 30))

    def test_same_stem_requires_unambiguous_played_path(self):
        other = "Roms/SFC/Harbor.sfc"
        self.put(other)
        self.log("Core One/Harbor", "0:03:00")
        self.log("Core Two/Harbor", "0:01:00")
        self.assertEqual(self.read().unmatched_logs, 2)
        self.put("RetroArch/content_history.lpl", {"items": [
            {"core_name": "Handheld (Core One)", "path": f"/mnt/SDCARD/{self.game}"},
            {"core_path": "/cores/core_two_libretro.so", "path": other},
        ]})
        self.assertEqual(self.read().unmatched_logs, 0)
        self.assertEqual(self.stats[self.game].seconds, 180)
        self.assertEqual(self.stats[other].seconds, 60)

    def test_removed_rom_not_attributed_to_another_system(self):
        self.log("Another/Cloud", "0:02:00")
        self.put("RetroArch/content_history.lpl",
                 {"items": [{"path": "Roms/GB/Cloud.gb", "core_name": "GB (Another)"}]})
        self.assertEqual(self.read().unmatched_logs, 1)
        self.assertIsNone(self.stats[self.other].seconds)

    def test_archive_and_best_paths(self):
        path = "Best/01_Mix/Roms/Game.zip"
        self.put(path)
        self.put("Roms/recentlist.json", {"rompath": "/mnt/SDCARD/Best/01_Mix/./Roms/Game.zip"})
        self.put("RetroArch/content_history.lpl", {"items": [
            {"path": "/mnt/SDCARD/Best/01_Mix/Roms/Game.zip#Game.nes"}
        ]})
        self.log("Core/Game", "1:01:20")
        result = self.read()
        self.assertEqual(result.stock_order, (path,))
        self.assertEqual(result.retroarch_order, (path,))
        self.assertEqual(self.stats[path].seconds, 3680)

    def test_corrupt_entries_and_escape_paths_ignored(self):
        self.put("Roms/recentlist.json", [
            {"rompath": data} for data in [None, {}, [], "../" + self.game, "/tmp/" + self.game,
                                           "C:/" + self.game, "/mnt/SDCARD/../" + self.game,
                                           "./" + self.game + "\x00", self.game + "\ud800"]
        ])
        self.put("RetroArch/content_history.lpl", {"items": "no"})
        self.log("Core/Harbor", "0:60:10")
        self.log("Core/Cloud", "0:01:01", "2099-12-31 23:59:59")
        result = self.read()
        self.assertEqual(result.stock_order, ())
        self.assertEqual(result.invalid_dates, 1)
        self.assertIsNone(self.stats[self.game].seconds)
        self.assertEqual(self.stats[self.other].seconds, 61)
        self.assertIsNone(self.stats[self.other].last_played)

    def test_oversized_log_and_invalid_json_are_local_failures(self):
        self.put("RetroArch/.retroarch/playlists/logs/Harbor.lrtl", " " * 40000)
        self.log("Cloud", "0:09:00")
        self.put("Roms/recentlist.json", b"\xff{")
        result = self.read()
        self.assertEqual(result.skipped, 2)
        self.assertEqual(self.stats[self.other].seconds, 540)

    def test_creation_timestamp_not_mtime(self):
        path = self.card / self.game
        # A later mtime keeps the birth time. APFS moves it back to an older mtime.
        later = path.stat().st_mtime + 7200
        os.utime(path, (later, later))
        self.read()
        birth = getattr(path.stat(), "st_birthtime", None)
        if birth is not None:
            self.assertEqual(self.stats[self.game].added, datetime.fromtimestamp(birth))
        else:
            self.assertIsNone(self.stats[self.game].added)

    def test_junction_or_link_never_followed(self):
        self.put("Roms/recentlist.json", {"rompath": self.game})
        games = scan(self.card)
        info = (self.card / "Roms/recentlist.json").lstat()
        with patch("trimui.activity._link", side_effect=lambda value: value.st_ino == info.st_ino):
            result = read_activity(self.card, games)
            self.assertEqual(result.stock_order, ())
            self.assertEqual(result.skipped, 1)
