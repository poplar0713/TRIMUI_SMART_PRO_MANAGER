"""Bounded structural checks on a ROM prefix. No game, emulator or BIOS is loaded."""
from struct import unpack_from
from zlib import crc32


_N64 = (b"\x80\x37\x12\x40", b"\x37\x80\x40\x12", b"\x40\x12\x37\x80")
_SEVEN = b"7z\xbc\xaf\x27\x1c"
_SIGNATURES = (
    ((b"PK\x03\x04", b"PK\x05\x06"), ("zip", "gbz")),
    ((_SEVEN,), ("7z",)),
    ((b"Rar!\x1a\x07",), ("rar",)),
    ((b"MComprHD",), ("chd",)),
    ((b"\0PBP",), ("pbp",)),
    ((b"CISO",), ("cso",)),
    ((b"NES\x1a",), ("nes",)),
    (_N64, ("z64", "n64", "v64")),
)


def _gb(data, size):
    # https://gbdev.io/pandocs/The_Cartridge_Header.html
    if (-sum(data[0x134:0x14D]) - 25) & 255 != data[0x14D]:
        return "suspect"
    # An unusual size can be a trimmed image, a patch or a homebrew build.
    code = data[0x148]
    return "header" if code <= 8 and size == 32768 << code else "suspect"


def _gba(data, size):
    # GBATEK, GBA and NDS cartridge headers: https://doc.kodewerx.org/documents/gbatek.html
    if size == 0xC0:
        return "invalid"  # A header without any game data.
    valid = data[0xB2] == 0x96 and (sum(data[0xA0:0xBE]) + 0x19) & 255 == 0
    return "header" if valid else "suspect"


def _nds(data, size):
    crc = 0xFFFF
    for byte in data[:0x15E]:
        crc ^= byte
        for _ in range(8):
            crc = (crc >> 1) ^ (0xA001 if crc & 1 else 0)
    if crc != int.from_bytes(data[0x15E:0x160], "little"):
        return "suspect"
    # Trimmed DS games need not fill the advertised card capacity. Only the
    # actual ARM9 and ARM7 segments must be present.
    for entry in (0x20, 0x30):
        offset, length = unpack_from("<I8xI", data, entry)
        if offset + length > size:
            return "invalid"
        if offset < 0x160 or not length:
            return "suspect"
    return "header"


def _nes_bytes(low, high, unit):
    # https://www.nesdev.org/wiki/NES_2.0
    if high == 15:
        return (2 * (low & 3) + 1) << (low >> 2)
    return ((high << 8) | low) * unit


def _nes(data, size):
    if not data.startswith(b"NES\x1a"):
        return "suspect"  # Some emulators handle headerless dumps.
    offset = 16 + (512 if data[6] & 4 else 0)
    high = data[9] if data[7] & 12 == 8 else 0
    prg = _nes_bytes(data[4], high & 15, 16384)
    chr_size = _nes_bytes(data[5], high >> 4, 8192)
    if offset + prg + chr_size > size:
        # Older iNES dumps can have stray NES 2.0 flags in the padding.
        if high and offset + data[4] * 16384 + data[5] * 8192 <= size:
            return "suspect"
        return "invalid"
    return "header" if prg else "suspect"


def _n64(data, size):
    # https://n64dev.org/romformats.html — extensions do not dictate byte order.
    return "header" if data.startswith(_N64) and size >= 4096 and size % 4 == 0 else "suspect"


def _md(data, size):
    # https://www.plutiedev.com/rom-header
    return "header" if data[0x100:0x104] == b"SEGA" and size > 512 else "suspect"


def _iso(data, size):
    # https://wiki.osdev.org/ISO_9660 — both byte orders of each volume field.
    # Do not assume every .iso is a standard 2048-byte-sector disc image.
    pvd = 16 * 2048
    if data[pvd:pvd + 7] != b"\x01CD001\x01":
        return "unknown"
    blocks = int.from_bytes(data[pvd + 80:pvd + 84], "little")
    unit = int.from_bytes(data[pvd + 128:pvd + 130], "little")
    if (blocks != int.from_bytes(data[pvd + 84:pvd + 88], "big")
            or unit != int.from_bytes(data[pvd + 130:pvd + 132], "big")
            or unit != 2048 or blocks <= 16 or blocks * unit > size):
        return "suspect"
    return "header"


def _chd(data, size):
    # https://github.com/mamedev/mame/blob/master/src/lib/util/chd.h
    if not data.startswith(b"MComprHD"):
        return "invalid"
    length, version = unpack_from(">II", data, 8)
    if length < 16 or length >= size:
        return "invalid"
    if version not in range(1, 6):
        return "suspect"
    if length != (76, 80, 120, 108, 124)[version - 1]:
        return "invalid"
    if version == 5:
        if len(data) < length:
            return "unknown"
        logical, mapping, metadata, hunk, unit = unpack_from(">QQQII", data, 32)
        if not (logical and hunk and unit and length <= mapping < size and metadata < size):
            return "invalid"
    return "header"


def _pbp(data, size):
    # https://github.com/hrydgard/ppsspp/blob/master/Core/ELF/PBPReader.h
    if not data.startswith(b"\0PBP"):
        return "suspect" if data.startswith(b"\x7fELF") else "invalid"
    offsets = unpack_from("<8I", data, 8)
    if offsets[0] < 40 or offsets[0] >= size or offsets[-1] > size:
        return "invalid"
    return "header" if all(a <= b for a, b in zip(offsets, offsets[1:])) else "invalid"


def _cso(data, size):
    # https://github.com/hrydgard/ppsspp/blob/master/Core/FileSystems/BlockDevices.cpp
    if not data.startswith(b"CISO"):
        return "suspect" if data.startswith(b"ZISO") else "invalid"
    total, block, version, shift = unpack_from("<QIBB", data, 8)
    if not total or block < 2048 or block & (block - 1):
        return "invalid"
    entries = (total + block - 1) // block + 1
    if 24 + entries * 4 > size:
        return "invalid"
    return "header" if version <= 2 and shift <= 20 else "suspect"


def _seven(data, size):
    # https://www.7-zip.org/recover.html
    if not data.startswith(_SEVEN) or crc32(data[12:32]) != int.from_bytes(data[8:12], "little"):
        return "invalid"
    offset, length = unpack_from("<QQ", data, 12)
    if not length or 32 + offset + length > size:
        return "invalid"
    return "unknown"  # No 7z member data was checked.


_CHECKS = {
    "gb": (0x150, _gb), "gbc": (0x150, _gb),
    "gba": (0xC0, _gba), "agb": (0xC0, _gba),
    "nds": (0x160, _nds), "nes": (16, _nes),
    "n64": (64, _n64), "z64": (64, _n64), "v64": (64, _n64),
    "md": (512, _md), "gen": (512, _md), "32x": (512, _md), "iso": (17 * 2048, _iso),
    "chd": (16, _chd), "pbp": (40, _pbp), "cso": (24, _cso), "7z": (32, _seven),
}


def check_header(ext: str, head: bytes, size: int) -> str:
    """Inspect a file or archive member prefix, using its full uncompressed size."""
    if size <= 0:
        return "invalid"
    ext = ext.lower().lstrip(".")
    for signatures, extensions in _SIGNATURES:
        if head.startswith(signatures) and ext not in extensions:
            return "wrong"
    if ext not in _CHECKS:
        return "unknown"
    minimum, check = _CHECKS[ext]
    if size < minimum:
        return "invalid"
    if len(head) < minimum:
        return "unknown"
    return check(head, size)
