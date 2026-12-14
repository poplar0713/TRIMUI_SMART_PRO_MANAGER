"""Read the UMD identity from PSP_GAME/PARAM.SFO, without mounting the image.

Disc metadata describes the game, not the integrity or authenticity of the dump.
"""
from dataclasses import dataclass
from pathlib import Path
import re
import stat
from struct import error as StructError, unpack_from
import zlib

from .library import _link


@dataclass(frozen=True)
class Metadata:
    title: str
    disc_id: str
    disc_number: int
    disc_total: int
    version: str
    region: str


_SECTOR = 2048
_LIMIT = 65536  # Per directory or metadata file, never the size of the game.
_REGIONS = {"K": "Korea", "U": "USA", "E": "Europe", "J": "Japan", "A": "Asia"}


class _Disc:
    """Random access to raw sectors or CISO v1 frames, without loading the index."""

    def __init__(self, stream, size, compressed, cancel):
        self.stream, self.size, self.cancel = stream, size, cancel
        self.length = size
        self.frame = 0
        if compressed:
            # CISO v1 has a fixed header. Older tools write zero in its size field.
            # https://github.com/hrydgard/ppsspp/blob/master/Core/FileSystems/BlockDevices.cpp
            magic, _, self.length, frame, version, self.shift = unpack_from("<4sIQIBB", self._read(0, 24))
            if magic != b"CISO" or version > 1 or self.shift > 15:
                raise ValueError("CSO format")
            if not _SECTOR <= frame <= _LIMIT or frame & (frame - 1):
                raise ValueError("frame size")
            self.frame = frame
            self.index_end = 24 + 4 * ((self.length + frame - 1) // frame + 1)
            if self.index_end >= size:
                raise ValueError("index")

    def _read(self, offset, count):
        if self.cancel and self.cancel.is_set():
            raise InterruptedError()
        if not 0 < count <= _LIMIT * 2 or offset + count > self.size:
            raise ValueError("read bounds")
        self.stream.seek(offset)
        data = self.stream.read(count)
        if len(data) != count:
            raise ValueError("short read")
        return data

    def _block(self, number):
        first, last = unpack_from("<II", self._read(24 + 4 * number, 8))
        start = (first & 0x7fffffff) << self.shift
        end = (last & 0x7fffffff) << self.shift
        if not self.index_end <= start < end <= self.size:
            raise ValueError("frame offsets")
        expected = min(self.frame, self.length - number * self.frame)
        if first & 0x80000000:
            if end - start < expected:
                raise ValueError("short frame")
            return self._read(start, expected)
        inflater = zlib.decompressobj(-15)
        data = inflater.decompress(self._read(start, end - start), self.frame + 1)
        if not inflater.eof or not expected <= len(data) <= self.frame:
            raise ValueError("deflate frame")
        return data

    def extent(self, sector, size):
        offset = sector * _SECTOR
        if not 0 < size <= _LIMIT or offset + size > self.length:
            raise ValueError("extent")
        if not self.frame:
            return self._read(offset, size)
        first, skip = divmod(offset, self.frame)
        last = (offset + size - 1) // self.frame
        return b"".join(self._block(i) for i in range(first, last + 1))[skip:skip + size]


def _record(disc, record, directory):
    # ISO 9660 directory records. Only accept a single, contiguous extent.
    if len(record) < 34 or record[1] or record[26] or record[27]:
        raise ValueError("non-contiguous record")
    if record[25] & 0x82 != (2 if directory else 0):
        raise ValueError("directory record")
    return disc.extent(unpack_from("<I", record, 2)[0], unpack_from("<I", record, 10)[0])


def _child(disc, entries, name, directory):
    pos = 0
    while pos < len(entries):
        length = entries[pos]
        if not length:
            pos = (pos // _SECTOR + 1) * _SECTOR
            continue
        if length < 34 or pos + length > len(entries) or pos % _SECTOR + length > _SECTOR:
            raise ValueError("directory bounds")
        if entries[pos + 32] + 33 > length:
            raise ValueError("directory bounds")
        record = entries[pos:pos + length]
        filename = record[33:33 + record[32]].upper()
        if filename in (name, name + b";1"):
            return _record(disc, record, directory)
        pos += length
    raise ValueError("missing entry")


def _sfo(data):
    magic, _, keys, values, count = unpack_from("<4s4I", data)
    if magic != b"\0PSF" or count > 512 or not 20 + count * 16 <= keys < values < len(data):
        raise ValueError("SFO header")
    fields = {}
    for i in range(count):
        key, fmt, size, capacity, offset = unpack_from("<HHIII", data, 20 + i * 16)
        stop = data.index(b"\0", keys + key, values)
        key = data[keys + key:stop]
        if key not in (b"TITLE", b"CATEGORY", b"DISC_ID", b"DISC_VERSION", b"DISC_NUMBER", b"DISC_TOTAL"):
            continue
        if key in fields or not 0 < size <= min(capacity, 2048) or values + offset + size > len(data):
            raise ValueError("SFO entry")
        raw = data[values + offset:values + offset + size]
        if key in (b"DISC_NUMBER", b"DISC_TOTAL"):
            if fmt != 0x404 or size != 4:
                raise ValueError("SFO integer")
            fields[key] = int.from_bytes(raw, "little")
        else:
            if fmt != 0x204:
                raise ValueError("SFO text")
            fields[key] = " ".join(raw.partition(b"\0")[0].decode("utf8").split())
    title = fields.get(b"TITLE", "")
    serial = fields.get(b"DISC_ID", "").upper()
    version = fields.get(b"DISC_VERSION", "")
    if fields.get(b"CATEGORY") != "UG" or not re.fullmatch(r"[A-Z]{4}-?[0-9]{5}", serial):
        return None
    if not title or len(title) > 256 or not title.isprintable() or len(version) > 24 or not version.isprintable():
        return None
    number, total = fields.get(b"DISC_NUMBER", 0), fields.get(b"DISC_TOTAL", 0)
    if max(number, total) > 99 or (total and number > total):
        return None
    region = _REGIONS.get(serial[2], "") if serial.startswith(("UC", "UL")) and serial[3] == "S" else ""
    return Metadata(title, serial.replace("-", ""), number, total, version, region)


def read_metadata(path: Path, *, cancel=None) -> Metadata | None:
    """Read only the primary descriptor, two small directories and the SFO."""
    path = Path(path)
    ext = path.suffix.lower()
    if ext not in (".iso", ".cso") or (cancel and cancel.is_set()):
        return None
    try:
        info = path.lstat()
        if not stat.S_ISREG(info.st_mode) or _link(info):
            return None
        with path.open("rb") as stream:
            disc = _Disc(stream, info.st_size, ext == ".cso", cancel)
            pvd = disc.extent(16, _SECTOR)
            if pvd[:7] != b"\x01CD001\x01" or pvd[8:40].rstrip(b" \0") != b"PSP GAME":
                return None
            if unpack_from("<H", pvd, 128)[0] != _SECTOR or pvd[156] != 34:
                return None
            # The image can have trailing padding outside the declared volume.
            if unpack_from("<I", pvd, 80)[0] * _SECTOR > disc.length:
                return None
            root = _record(disc, pvd[156:190], True)
            game = _child(disc, root, b"PSP_GAME", True)
            result = _sfo(_child(disc, game, b"PARAM.SFO", False))
            serial = re.match(rb"([A-Z]{4})-?([0-9]{5})\|", pvd[883:])
            if result and serial and result.disc_id != (serial[1] + serial[2]).decode("ascii"):
                return None
            return result
    except (OSError, ValueError, OverflowError, StructError, zlib.error):
        return None
