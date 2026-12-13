"""Synthetic header fields only, no cartridge images or external programs."""
from struct import pack, pack_into
import unittest
from zlib import crc32

from trimui.rom_formats import check_header


class HeaderTests(unittest.TestCase):
    def test_unsupported_and_renamed_formats(self):
        self.assertEqual(check_header("a26", b"raw", 4096), "unknown")
        self.assertEqual(check_header("bin", b"", 0), "invalid")
        self.assertEqual(check_header("gb", b"short prefix", 32768), "unknown")
        for ext, data in (("gba", b"PK\x03\x04"), ("gbc", b"NES\x1a"),
                          ("bin", b"Rar!\x1a\x07"), ("iso", b"MComprHD"),
                          ("nes", b"7z\xbc\xaf\x27\x1c")):
            with self.subTest(ext=ext):
                self.assertEqual(check_header(ext, data, 70000), "wrong")

    def test_gb_complement_and_size(self):
        header = bytearray(0x150)
        header[0x14D] = 231
        for ext in ("gb", "gbc"):
            self.assertEqual(check_header(ext, header, 32768), "header")
            self.assertEqual(check_header(ext, header, 32767), "suspect")
        header[0x134] = 1
        self.assertEqual(check_header("gb", header, 32768), "suspect")

    def test_gba_fixed_field_and_complement(self):
        data = bytearray(0xC0)
        data[0xB2], data[0xBD] = 0x96, 0x51
        self.assertEqual(check_header("agb", data, 1024), "header")
        self.assertEqual(check_header("gba", data, 191), "invalid")
        data[0xBC] = 1
        self.assertEqual(check_header("gba", data, 1024), "suspect")
        data[0xB2] -= 1
        self.assertEqual(check_header("gba", data, 1024), "suspect")

    def test_nds_crc_and_both_segments(self):
        data = bytearray(0x160)
        pack_into("<I8xI", data, 0x20, 0x4000, 0x100)
        pack_into("<I8xI", data, 0x30, 0x8000, 0x200)
        pack_into("<H", data, 0x15E, 0xCB73)
        self.assertEqual(check_header("nds", data, 0x8200), "header")
        self.assertEqual(check_header("nds", data, 0x81FF), "invalid")
        data[0x15F] = 0
        self.assertEqual(check_header("nds", data, 0x8200), "suspect")

    def test_ines_trainer_and_nes2_exponent(self):
        data = bytearray(16)
        data[:7] = b"NES\x1a\x01\x01\x04"
        size = 16 + 512 + 16384 + 8192
        self.assertEqual(check_header("nes", data, size), "header")
        self.assertEqual(check_header("nes", data, size - 1), "invalid")
        data[4], data[7], data[9] = 14 << 2, 8, 15
        self.assertEqual(check_header("nes", data, size), "header")
        self.assertEqual(check_header("nes", data, size - 1), "invalid")
        self.assertEqual(check_header("nes", bytes(16), size), "suspect")

    def test_n64_byte_orders_and_megadrive(self):
        for signature in ("80371240", "37804012", "40123780"):
            data = bytes.fromhex(signature) + bytes(60)
            self.assertEqual(check_header("n64", data, 8192), "header")
            self.assertEqual(check_header("z64", data, 8192), "header")
            self.assertEqual(check_header("v64", data, 8192), "header")
        data = bytearray(512)
        data[0x100:0x104] = b"SEGA"
        self.assertEqual(check_header("md", data, 4096), "header")
        self.assertEqual(check_header("bin", data, 4096), "unknown")

    def test_chd_lengths_and_offsets(self):
        data = bytearray(124)
        pack_into(">8sII", data, 0, b"MComprHD", 124, 5)
        pack_into(">QQQII", data, 32, 8192, 124, 0, 4096, 2048)
        self.assertEqual(check_header("chd", data, 1024), "header")
        self.assertEqual(check_header("chd", data, 124), "invalid")
        pack_into(">Q", data, 40, 1024)
        self.assertEqual(check_header("chd", data, 1024), "invalid")

    def test_pbp_subfile_offsets_and_cso_index(self):
        pbp = pack("<4sI8I", b"\0PBP", 1, 40, 48, 48, 48, 48, 48, 48, 80)
        self.assertEqual(check_header("pbp", pbp, 80), "header")
        self.assertEqual(check_header("pbp", pbp, 79), "invalid")
        cso = pack("<4sIQIBB2x", b"CISO", 24, 4096, 2048, 1, 0)
        self.assertEqual(check_header("cso", cso, 2048), "header")
        self.assertEqual(check_header("cso", cso, 35), "invalid")

    def test_iso_volume_fields_and_nonstandard_image(self):
        data = bytearray(2048 * 17)
        size = 2048 * 256
        self.assertEqual(check_header("iso", data, size), "unknown")
        offset = 16 * 2048
        data[offset:offset + 7] = b"\x01CD001\x01"
        data[offset + 80:offset + 88] = pack("<I", 256) + pack(">I", 256)
        data[offset + 128:offset + 132] = pack("<H", 2048) + pack(">H", 2048)
        self.assertEqual(check_header("iso", data, size), "header")
        self.assertEqual(check_header("iso", data, size - 2048), "suspect")

    def test_7z_start_crc_does_not_certify_the_contents(self):
        fields = pack("<QQI", 100, 16, 0)
        head = b"7z\xbc\xaf\x27\x1c\0\x04" + pack("<I", crc32(fields)) + fields
        self.assertEqual(check_header("7z", head, 148), "unknown")
        self.assertEqual(check_header("7z", head, 147), "invalid")
        self.assertEqual(check_header("7z", head[:-1] + b"\x01", 148), "invalid")
