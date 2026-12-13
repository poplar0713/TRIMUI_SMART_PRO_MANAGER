"""Synthetic ZIP fixtures only. No game software or card required."""
from pathlib import Path
import stat
import tempfile
from threading import Event
import unittest
from unittest.mock import patch
import zipfile

from trimui import zip_check


class ZipChecks(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "검사.zip"
        self.cancel = Event()

    def write(self, *entries, method=zipfile.ZIP_DEFLATED):
        with zipfile.ZipFile(self.path, "w", compression=method) as archive:
            for name, data in entries:
                archive.writestr(name, data)

    def check(self, system="GBA", extensions=("gba", "zip")):
        return zip_check.check_zip(self.path, system, extensions, self.cancel)

    def test_streams_and_forwards_header_without_extraction(self):
        raw = bytes(range(256)) * 1000
        self.write(("Roms/", b""), ("Roms/게임.GBA", raw), ("readme.txt", b"hello"))
        with patch.object(zip_check, "check_header", return_value="header") as check:
            self.assertEqual(self.check(), "zip_ok")
            check.assert_called_once_with("gba", raw[:65536], len(raw))
        self.assertEqual(list(self.path.parent.iterdir()), [self.path])

    def test_member_format_results(self):
        self.write(("game.gba", b"fixture"))
        for code in ("wrong", "invalid", "suspect", "unknown"):
            with self.subTest(code=code), patch.object(zip_check, "check_header", return_value=code):
                self.assertEqual(self.check(), "zip_basic" if code == "unknown" else code)

    def test_real_header_check_in_an_archive(self):
        header = bytearray(256)
        header[0xB2] = 0x96
        header[0xBD] = (-sum(header[0xA0:0xBD]) - 0x19) & 255
        self.write(("synthetic.gba", header))
        self.assertEqual(self.check(), "zip_ok")
        header[0xBD] ^= 1
        self.write(("synthetic.gba", header))
        self.assertEqual(self.check(), "suspect")
        self.write(("synthetic.gba", b"NES\x1a" + bytes(256)))
        self.assertEqual(self.check(), "wrong")

    def test_compatibility_and_ambiguous_selection(self):
        self.write(("__MACOSX/._game.gba", b"meta"), ("readme.txt", b"instructions"))
        self.assertEqual(self.check(), "zip_wrong")
        self.write(("game.gba", b"fixture"))
        self.assertEqual(self.check("GB", ("gb", "gbc", "zip")), "zip_wrong")
        self.assertEqual(self.check("GB", ("zip",)), "zip_wrong")
        self.write(("chip.02", b"chip"), ("chip.03", b"other"))
        for kind in ("ARCADE", "FBNEO", "CPS3", "MAME", "CUSTOM"):
            self.assertEqual(self.check(kind, ("zip",)), "zip_basic")
        self.write(("one.gba", b"one"), ("two.gba", b"two"))
        with patch.object(zip_check, "check_header", return_value="header"):
            self.assertEqual(self.check(), "zip_basic")

    def test_bad_crc_in_non_rom_member(self):
        self.write(("game.gba", b"fixture"), ("note.txt", b"original"), method=zipfile.ZIP_STORED)
        self.path.write_bytes(self.path.read_bytes().replace(b"original", b"replaced"))
        with patch.object(zip_check, "check_header", return_value="header"):
            self.assertEqual(self.check(), "zip_broken")

    def test_malformed_and_empty(self):
        self.path.write_bytes(b"not a zip")
        self.assertEqual(self.check(), "zip_broken")
        self.write()
        self.assertEqual(self.check(), "zip_broken")
        self.write(("empty.gba", b""), ("folder/", b""))
        self.assertEqual(self.check(), "zip_broken")
        self.write(("game.gba", b"fixture"))
        self.path.write_bytes(self.path.read_bytes()[:-12])
        self.assertEqual(self.check(), "zip_broken")

    def test_unsafe_entries_and_encryption(self):
        link = zipfile.ZipInfo("symlink")
        link.create_system = 3
        link.external_attr = (stat.S_IFLNK | 0o777) << 16
        for name in ("../game.gba", "sub/../bad.gba", "/bad", "C:/bad", "sub\\..\\bad", link):
            with self.subTest(name=name):
                self.write((name, b"fixture"))
                self.assertEqual(self.check(), "zip_unsafe")
        self.write(("game.gba", b"fixture"))
        archive = bytearray(self.path.read_bytes())
        archive[6] |= 1
        archive[archive.index(b"PK\x01\x02") + 8] |= 1
        self.path.write_bytes(archive)
        self.assertEqual(self.check(), "zip_locked")

    def test_budgets_and_non_streaming_codecs(self):
        self.write(("one.gba", b"fixture"), ("two.gba", b"fixture"))
        for limit, maximum in (("_MAX_BYTES", 10), ("_MAX_ENTRIES", 1), ("_MAX_DIRECTORY", 70)):
            with self.subTest(limit=limit), patch.object(zip_check, limit, maximum):
                self.assertEqual(self.check(), "zip_limit")
        self.write(("padded.gba", bytes(9 * 1024 * 1024)))
        self.assertEqual(self.check(), "zip_limit")
        self.write(("fixture.gba", b"fixture"), method=zipfile.ZIP_BZIP2)
        self.assertEqual(self.check(), "zip_limit")

    def test_cancel_before_and_during_check(self):
        self.cancel.set()
        self.assertEqual(self.check(), "cancelled")
        self.cancel.clear()
        self.write(("fixture.gba", bytes(200000)))
        original = zipfile.ZipExtFile.read

        def first_block(source, size):
            self.cancel.set()
            return original(source, size)

        with patch.object(zipfile.ZipExtFile, "read", first_block):
            self.assertEqual(self.check(), "cancelled")
