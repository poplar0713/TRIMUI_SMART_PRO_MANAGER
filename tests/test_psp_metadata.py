from io import BytesIO
from pathlib import Path
from struct import pack, pack_into
from tempfile import TemporaryDirectory
from threading import Event
import unittest
from unittest.mock import patch
import zlib

from trimui.psp_metadata import Metadata, read_metadata


SECTOR = 2048
EXPECTED = Metadata("구름 여행", "UCKS99999", 1, 2, "2.01", "Korea")


def _sfo(**overrides):
    fields = dict(TITLE="구름\n여행", CATEGORY="UG", DISC_ID="ucks-99999",
                  DISC_NUMBER=1, DISC_TOTAL=2, DISC_VERSION="2.01")
    fields.update(overrides)
    keys = values = entries = b""
    for key, value in fields.items():
        number = isinstance(value, int)
        raw = pack("<I", value) if number else value.encode() + b"\0"
        capacity = (len(raw) + 3) & ~3
        entries += pack("<HHIII", len(keys), 0x404 if number else 0x204, len(raw), capacity, len(values))
        keys += key.encode() + b"\0"
        values += raw.ljust(capacity, b"\0")
    keys += bytes(-len(keys) % 4)
    pos = 20 + len(entries)
    return pack("<4s4I", b"\0PSF", 0x101, pos, pos + len(keys), len(fields)) + entries + keys + values


def _entry(name, sector, size=SECTOR, directory=True):
    entry = bytearray(33 + len(name) + (len(name) + 1) % 2)
    entry[0], entry[25], entry[32] = len(entry), 2 if directory else 0, len(name)
    for offset, value in ((2, sector), (10, size)):
        pack_into("<I", entry, offset, value)
        pack_into(">I", entry, offset + 4, value)
    entry[33:33 + len(name)] = name
    return entry


def _iso(**fields):
    """A small synthetic disc with the game directory in the second root sector."""
    data = bytearray(SECTOR * 24)
    pvd = memoryview(data)[16 * SECTOR:17 * SECTOR]
    pvd[:16] = b"\x01CD001\x01\0PSP GAME"
    pack_into("<I", pvd, 80, 24)
    pack_into("<H", pvd, 128, SECTOR)
    pvd[156:190] = _entry(b"\0", 18, SECTOR * 2)
    sfo = _sfo(**fields)
    for sector, content in ((18, _entry(b"\0", 18, SECTOR * 2)),
                            (19, _entry(b"PSP_GAME", 20)),
                            (20, _entry(b"PARAM.SFO;1", 21, len(sfo), False)), (21, sfo)):
        data[sector * SECTOR:sector * SECTOR + len(content)] = content
    return data


def _cso(oversized=False):
    frame = 4096
    data = _iso()
    count = len(data) // frame
    result = bytearray(pack("<4sIQIBB2x", b"CISO", 0, len(data), frame, 1, 1))
    result.extend(bytes((count + 1) * 4))
    for i in range(count):
        raw = data[i * frame:(i + 1) * frame]
        plain = i == 9
        pack_into("<I", result, 24 + i * 4, (len(result) >> 1) | (int(plain) << 31))
        if oversized and i == 8:
            raw.extend(bytes(frame))
        result.extend(raw if plain else zlib.compress(raw)[2:-4])
        result.extend(bytes(len(result) % 2))
    pack_into("<I", result, 24 + count * 4, len(result) >> 1)
    return result


class PspMetadataTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "untitled.ISO"

    def test_umd_identity_and_no_modifications(self):
        data = _iso()
        self.path.write_bytes(data)
        self.assertEqual(read_metadata(self.path), EXPECTED)
        self.assertEqual(self.path.read_bytes(), data)

    def test_four_small_reads_and_mid_scan_cancellation(self):
        data = _iso()
        self.path.write_bytes(data)
        for cancel_after in (0, 2):
            seen = []
            stop = Event()

            class Reader(BytesIO):
                def read(self, count=-1):
                    seen.append(count)
                    if len(seen) == cancel_after:
                        stop.set()
                    return super().read(count)

            with patch.object(Path, "open", return_value=Reader(data)):
                result = read_metadata(self.path, cancel=stop)
            self.assertEqual(result, None if cancel_after else EXPECTED)
            sizes = [SECTOR, 2 * SECTOR, SECTOR, len(_sfo())]
            self.assertEqual(seen, sizes[:cancel_after] if cancel_after else sizes)

    def test_unknown_region_is_not_guessed(self):
        self.path.write_bytes(_iso(DISC_ID="ZZKS99999"))
        self.assertEqual(read_metadata(self.path).region, "")

    def test_mixed_cso_with_alignment(self):
        path = self.path.with_suffix(".cso")
        path.write_bytes(_cso())
        self.assertEqual(read_metadata(path), EXPECTED)

    def test_invalid_cso_index_and_oversized_inflation(self):
        path = self.path.with_suffix(".cso")
        data = _cso()
        pack_into("<I", data, 24 + 8 * 4, 0)
        for bad in (data, _cso(oversized=True), b"CISO", _iso()):
            path.write_bytes(bad)
            self.assertIsNone(read_metadata(path))

    def test_bad_offsets_foreign_discs_and_conflicting_ids(self):
        for sector, pos, bad in ((16, 8, b"DVD"), (16, 883, b"UCUS-99999|"),
                                 (16, 158, b"\xff" * 4), (19, 10, pack("<I", 65537)),
                                 (20, 25, b"\x80"), (20, 32, b"\xff"), (20, 33, b"../"),
                                 (21, 0, b"X"), (21, 16, b"\xff" * 4), (21, 32, b"\xff" * 4)):
            with self.subTest(sector=sector, pos=pos):
                data = _iso()
                start = sector * SECTOR + pos
                data[start:start + len(bad)] = bad
                self.path.write_bytes(data)
                self.assertIsNone(read_metadata(self.path))

    def test_bad_fields_are_not_displayed(self):
        for fields in (dict(DISC_ID="../"), dict(CATEGORY="MS"), dict(DISC_NUMBER=3),
                       dict(TITLE="\u202e"), dict(TITLE=""), dict(DISC_TOTAL="x")):
            with self.subTest(fields=fields):
                self.path.write_bytes(_iso(**fields))
                self.assertIsNone(read_metadata(self.path))

    def test_missing_truncated_cancelled_and_unsupported(self):
        self.assertIsNone(read_metadata(self.path))
        self.path.write_bytes(_iso()[:-SECTOR])
        self.assertIsNone(read_metadata(self.path))
        self.path.write_bytes(_iso())
        stop = Event()
        stop.set()
        self.assertIsNone(read_metadata(self.path, cancel=stop))
        other = self.path.with_suffix(".bin")
        other.write_bytes(_iso())
        self.assertIsNone(read_metadata(other))
