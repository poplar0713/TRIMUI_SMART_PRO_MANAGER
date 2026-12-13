"""Read-only preflight and revalidation on disposable cards, using synthetic files."""
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
from threading import Event
import unittest
from unittest.mock import Mock, patch
from zipfile import ZipFile

from trimui import transfer
from trimui.i18n import TEXT


class InstallChecks(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.pc = Path(temp.name)
        self.root = self.pc / "card"
        for folder in ("Roms/GBA", "Roms/PS", "Roms/PSP", "Emus/handheld", "Imgs"):
            (self.root / folder).mkdir(parents=True)
        self.emu = self.root / "Emus/handheld"
        (self.emu / "config.json").write_text(
            '{"rompath":"../../Roms/GBA","extlist":"gba|zip","launch":"./play.sh"}')
        (self.emu / "play.sh").write_bytes(b"# synthetic launcher, never invoked")
        self.rom = self.pc / "test.gba"
        self.data = bytearray(4096)
        self.data[0xB2], self.data[0xBD] = 0x96, 0x51
        self.rom.write_bytes(self.data)
        self.token = transfer.card_token(self.root)
        self.cancel = Event()

    def contents(self):
        return {path: (path.read_bytes() if path.is_file() else None)
                for path in self.root.rglob("*")}

    def check(self, source=None, system="GBA", cover=None):
        before = self.contents()
        try:
            return transfer.check_install(self.root, self.token, system,
                                          source or self.rom, cover, self.cancel)
        finally:
            self.assertEqual(before, self.contents())

    def blocked(self, reason, *args):
        with self.assertRaises(transfer.InstallError) as caught:
            self.check(*args)
        self.assertEqual(caught.exception.reason, reason)
        self.assertIn("check_" + reason, TEXT)
        return caught.exception

    def test_card_specific_config_and_missing_launcher(self):
        review = self.check()
        self.assertTrue(review.passed)
        self.assertEqual(review.size, 4096)
        self.assertEqual(review.reason, "header")
        self.blocked("extension", self.rom, "PS")
        other = self.pc / "test.agb"
        other.write_bytes(self.data)
        self.blocked("extension", other)  # extlist takes priority over built-in defaults.
        (self.emu / "play.sh").unlink()
        self.assertEqual(self.check().reason, "engine")
        self.assertFalse(self.check().passed)
        with self.assertRaises(transfer.TransferError) as raised:
            transfer.install(self.root, "GBA", self.rom, reviewed=review)
        self.assertEqual(raised.exception.code, "changed")

    def test_changed_game_or_exchanged_card_blocks_write(self):
        review = self.check()
        self.rom.write_bytes(self.data + b"more data")
        with patch.object(transfer, "_transaction") as transaction:
            with self.assertRaises(transfer.TransferError) as raised:
                transfer.install(self.root, "GBA", self.rom, reviewed=review)
            self.assertEqual(raised.exception.code, "changed")
            with patch.object(transfer, "card_token", return_value=("replacement",)):
                with self.assertRaises(transfer.TransferError) as raised:
                    transfer.install(self.root, "GBA", self.rom, reviewed=review)
                self.assertEqual(raised.exception.code, "card")
            transaction.assert_not_called()

    def test_blocked_content_never_reaches_staging(self):
        with patch.object(transfer, "_transaction") as transaction:
            for raw, reason in ((b"", "empty"), (b"short", "invalid"),
                                (b"PK\x03\x04" + self.data, "wrong")):
                self.rom.write_bytes(raw)
                self.blocked(reason)
                with self.assertRaises(transfer.TransferError):
                    transfer.install(self.root, "GBA", self.rom)
            transaction.assert_not_called()

    def test_cover_duplicates_conflicts_and_space(self):
        invalid = self.pc / "cover.jpg"
        invalid.write_bytes(b"not an image")
        self.blocked("cover", self.rom, "GBA", invalid)
        with patch.object(transfer.shutil, "disk_usage", return_value=Mock(free=1234)):
            error = self.blocked("space")
            self.assertEqual(error.free, 1234)
            self.assertGreaterEqual(error.need, len(self.data))
        dest = self.root / "Roms/GBA/test.gba"
        dest.write_bytes(self.data)
        self.blocked("duplicate")
        dest.write_bytes(b"existing file")
        with self.assertRaises(transfer.TransferError) as raised:
            self.check()
        self.assertEqual(raised.exception.code, "conflict")

    def test_fat32_file_limit_without_allocating_a_large_file(self):
        with patch.object(transfer, "_fat32", return_value=True), patch.object(
            transfer, "_signature", return_value=(2**32, 1, 2, 3)
        ):
            self.blocked("fat")

    def test_nested_disc_files_and_cycles(self):
        playlist = self.pc / "disc.m3u"
        cue = self.pc / "tracks.cue"
        cue.write_text('FILE "sound track.bin" BINARY', encoding="utf-8")
        playlist.write_text("tracks.cue", encoding="utf-8")
        self.assertEqual(self.blocked("missing", playlist, "PS").detail, "sound track.bin")
        track = self.pc / "sound track.bin"
        track.write_bytes(b"")
        self.blocked("empty", playlist, "PS")
        track.write_bytes(b"track")
        result = self.check(playlist, "PS")
        self.assertEqual(result.reason, "links")
        self.assertFalse(result.passed)
        self.assertEqual(len(result.files), 3)
        playlist.write_text("disc.m3u", encoding="utf-8")
        self.blocked("cycle", playlist, "PS")
        playlist.write_text("../other.cue", encoding="utf-8")
        self.blocked("cycle", playlist, "PS")

    def test_archive_checked_again_before_copy(self):
        path = self.pc / "test.zip"
        with ZipFile(path, "w") as z:
            z.writestr("entry.gba", self.data)
        result = self.check(path)
        self.assertEqual(result.reason, "zip_ok")
        with ZipFile(path, "w") as z:
            z.writestr("wrong.gb", self.data)
        self.blocked("zip_wrong", path)
        with self.assertRaises(transfer.InstallError):
            transfer.install(self.root, "GBA", path, reviewed=result)
        self.assertFalse((self.root / "Roms/GBA/test.zip").exists())

    def test_generic_cd_image_is_not_confirmed_as_a_psp_game(self):
        iso = self.pc / "image.iso"
        content = bytearray(32 * 2048)
        offset = 16 * 2048
        content[offset:offset+7] = b"\x01CD001\x01"
        content[offset+80:offset+88] = struct.pack("<I", 32) + struct.pack(">I", 32)
        content[offset+128:offset+132] = struct.pack("<H", 2048) + struct.pack(">H", 2048)
        iso.write_bytes(content)
        self.assertEqual(self.check(iso, "PSP").reason, "unknown")
