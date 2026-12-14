"""Opt-in local ROM identification. Only the selected catalogue name leaves this PC."""
from __future__ import annotations

import binascii
from collections import OrderedDict
from contextlib import closing
from dataclasses import dataclass
import hashlib
import io
import os
from pathlib import Path
import re
import sqlite3
import stat
import struct
from threading import Lock
from urllib.parse import quote
import xml.etree.ElementTree as ET
import zipfile
import zlib

from PySide6.QtCore import QStandardPaths

from . import library, zip_check

# Metadata only. The app contains no copy of any DAT or game.
# https://github.com/libretro/libretro-database/tree/master/metadat/no-intro
# Libretro Database, CC BY-SA 4.0. Each download is converted to a local index.
ONLINE = {
    "ATARI2600": "Atari - 2600", "ATARI7800": "Atari - 7800",
    "FC": "Nintendo - Nintendo Entertainment System",
    "SFC": "Nintendo - Super Nintendo Entertainment System",
    "GB": "Nintendo - Game Boy", "GBC": "Nintendo - Game Boy Color",
    "GBA": "Nintendo - Game Boy Advance", "NDS": "Nintendo - Nintendo DS",
    "N64": "Nintendo - Nintendo 64", "NGP": "SNK - Neo Geo Pocket",
    "GG": "Sega - Game Gear", "MD": "Sega - Mega Drive - Genesis",
    "MS": "Sega - Master System - Mark III", "PCE": "NEC - PC Engine - TurboGrafx 16",
    "WS": "Bandai - WonderSwan", "PSP": "Sony - PlayStation Portable",
}
LIMIT = 48 * 1024 * 1024


@dataclass(frozen=True)
class Match:
    title: str
    region: str
    system: str
    crc32: str
    sha1: str
    ambiguous: bool = False
    strong: bool = True


def index_file() -> Path:
    return Path(QStandardPaths.writableLocation(QStandardPaths.AppLocalDataLocation)) / "titles.sqlite3"


def _check(cancel):
    if cancel and cancel.is_set():
        raise InterruptedError()


def _parse_xml(data):
    # No DTD resolution or custom entity definitions. Allow Redump's normal DOCTYPE.
    if b"\0" in data or b"<!ENTITY" in data:
        raise ValueError("XML")
    for _, elem in ET.iterparse(io.BytesIO(data)):
        if elem.tag in ("game", "machine"):
            name = elem.get("name") or elem.findtext("description")
            for rom in elem.iterfind("rom"):
                yield name, elem.get("region", ""), rom.attrib
            elem.clear()


def _parse_dat(data):
    """Read the CLRMamePro records used by Libretro, including quoted filenames."""
    name = region = ""
    for raw in data.decode("utf-8-sig").splitlines():
        line = raw.strip()
        if line in {"game (", "machine (", ")"}:
            name = region = ""
        elif line.startswith("name "):
            name = line[5:].strip().strip('"')
        elif line.startswith("region "):
            region = line[7:].strip().strip('"')
        elif name and line.startswith("rom ("):
            line = re.sub(r'"[^"]*"', "", line)
            yield name, region, dict(re.findall(r"\b(size|crc|sha1|status)\s+([a-zA-Z0-9]+)", line))


def _records(data, cancel):
    if not data or len(data) > LIMIT:
        raise ValueError("size")
    data = data.removeprefix(b"\xef\xbb\xbf").lstrip()
    reader = _parse_xml if data.startswith(b"<") else _parse_dat
    for i, (name, region, info) in enumerate(reader(data)):
        if i % 256 == 0:
            _check(cancel)
        if i >= 500_000:
            raise ValueError("limit")
        if not name or len(name) > 512 or not name.strip() or not name.isprintable():
            continue
        if info.get("status", "").lower() in {"nodump", "baddump"}:
            continue
        sha, crc, size = info.get("sha1", "").lower(), info.get("crc", "").lower(), info.get("size", "")
        if not (sha or crc) or (sha and not re.fullmatch("[0-9a-f]{40}", sha)):
            continue
        if crc and not re.fullmatch("[0-9a-f]{8}", crc):
            continue
        if size and not re.fullmatch("[0-9]{1,15}", size):
            continue
        if not region:
            region = re.search(r"\((USA|Japan|Europe|World|Korea|China|Asia|Australia|Brazil|"
                               r"France|Germany|Spain|Italy|Taiwan|Canada)(?:, [A-Za-z ]+)*\)", name)
            region = region[0][1:-1] if region else ""
        yield name.strip(), region[:72] if region.isprintable() else "", int(size or 0), crc, sha


def _download(system):
    from .art_catalog import _fetch
    url = "https://raw.githubusercontent.com/libretro/libretro-database/master/metadat/no-intro/"
    return _fetch(url + quote(ONLINE[system] + ".dat"), LIMIT)


def check_service():
    """Parse public metadata in memory without touching the user's index."""
    next(_records(_download("ATARI2600"), None))


def import_dat(system: str, path: Path | None = None, *, cancel=None) -> int:
    """Replace one system atomically. Keep the previous catalogue on failure."""
    system = system.upper()
    if system not in library._FORMATS:
        raise ValueError("platform")
    _check(cancel)
    if path is None:
        data = _download(system)
    else:
        if not stat.S_ISREG(path.lstat().st_mode):
            raise ValueError("file")
        with path.open("rb") as stream:
            data = stream.read(LIMIT + 1)
    db = index_file()
    db.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(db)) as conn, conn:
        conn.execute("CREATE TABLE IF NOT EXISTS roms (system TEXT, name TEXT, region TEXT,"
                     "size INTEGER, crc TEXT, sha TEXT)")
        conn.execute("CREATE INDEX IF NOT EXISTS crc_lookup ON roms(crc)")
        conn.execute("CREATE INDEX IF NOT EXISTS sha_lookup ON roms(sha)")
        conn.execute("CREATE INDEX IF NOT EXISTS platform ON roms(system)")
        conn.execute("DELETE FROM roms WHERE system=?", (system,))
        rows = ((system, *row) for row in _records(data, cancel))
        n = conn.executemany("INSERT INTO roms VALUES (?,?,?,?,?,?)", rows).rowcount
        _check(cancel)
        if not n:
            raise ValueError("no records")
    return n


def catalogues() -> dict[str, int]:
    db = index_file()
    if not db.is_file():
        return {}
    with closing(sqlite3.connect(db)) as conn:
        return dict(conn.execute("SELECT system, COUNT(*) FROM roms GROUP BY system"))


def _digest(stream, size, cancel):
    sha = hashlib.sha1(usedforsecurity=False)
    crc = 0
    seen = 0
    while True:
        _check(cancel)
        data = stream.read(1024 * 1024)
        if not data:
            break
        seen += len(data)
        if seen > size:
            return None
        sha.update(data)
        crc = binascii.crc32(data, crc)
    if seen == size and size > 0:
        return size, f"{crc:08x}", sha.hexdigest()


def _signature(info):
    return info.st_dev, info.st_ino, info.st_ctime_ns, info.st_mtime_ns, info.st_size


_hashes = OrderedDict()
_lock = Lock()


def single_member(z):
    if len(z.infolist()) > zip_check._MAX_ENTRIES:
        return None
    files = [m for m in z.infolist() if not m.is_dir()]
    if len(files) != 1:
        return None
    m = files[0]
    if (zip_check._unsafe(m) or m.flag_bits & 65 or m.file_size > zip_check._MAX_BYTES
            or m.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED)
            or m.file_size > max(8 * 1024 * 1024, 500 * m.compress_size)):
        return None
    return m


def payload_extension(path):
    ext = Path(path).suffix.lower() if path else ""
    if ext != ".zip":
        return ext
    try:
        with zip_check._Reader(Path(path).open("rb", buffering=0)) as reader, zipfile.ZipFile(reader) as z:
            m = single_member(z)
            return Path(m.filename).suffix.lower() if m else ext
    except (OSError, zipfile.BadZipFile, zip_check._Limit, NotImplementedError, EOFError,
            ValueError, OverflowError, struct.error, zlib.error, RuntimeError):
        return ext


def _hash(path, signature, cancel):
    """Hints only. Never use the cached hashes to authorize deletion or restoration."""
    size = signature[-1]
    if path.suffix.lower() != ".zip":
        with path.open("rb") as stream:
            result = _digest(stream, size, cancel)
    else:
        # Same bounded central-directory reader and limits as the installation check.
        if size > zip_check._MAX_BYTES:
            return None
        with zip_check._Reader(path.open("rb", buffering=0)) as reader, zipfile.ZipFile(reader) as z:
            m = single_member(z)
            if not m:
                return None
            with z.open(m) as stream:
                result = _digest(stream, m.file_size, cancel)
    if _signature(path.lstat()) == signature:
        return result


def fingerprint(path: Path, *, cancel=None):
    """Return (unpacked length, CRC32, SHA-1) or None for unsupported/unsafe input."""
    try:
        _check(cancel)
        path = Path(os.path.abspath(path))
        info = path.lstat()
        if library._link(info) or not stat.S_ISREG(info.st_mode):
            return None
        key = path, _signature(info)
        with _lock:
            if key in _hashes:
                _hashes.move_to_end(key)
                return _hashes[key]
        result = _hash(*key, cancel)
        if result:
            with _lock:
                _hashes[key] = result
                if len(_hashes) > 768:
                    _hashes.popitem(last=False)
        return result
    except (OSError, zipfile.BadZipFile, zip_check._Limit, NotImplementedError, EOFError,
            ValueError, OverflowError, struct.error, zlib.error, RuntimeError):
        return None


def identify(path: Path, system: str = "", *, cancel=None) -> Match | None:
    """Prefer a verified SHA-1. Never infer a match from a title or CRC collision."""
    db = index_file()
    if not db.is_file():
        return None
    info = fingerprint(path, cancel=cancel)
    if not info:
        return None
    try:
        return match_fingerprint(info, system)
    except sqlite3.Error:
        return None


def match_fingerprint(info, system: str = "") -> Match | None:
    """Look up an existing fingerprint. Only an unscoped search spans catalogues."""
    size, crc, sha = info
    with closing(sqlite3.connect(index_file().as_uri() + "?mode=ro", uri=True, timeout=1)) as conn:
        rows = conn.execute(
            "SELECT DISTINCT name,region,system,sha FROM roms "
            "WHERE (sha=? OR (sha='' AND crc=?)) AND (crc='' OR crc=?) AND size IN (0,?) "
            "AND (?='' OR system=?) LIMIT 200",
            (sha, crc, crc, size, system, system.upper()),
        ).fetchall()
    if not rows:
        return None
    strong = any(row[3] for row in rows)
    rows = [row for row in rows if bool(row[3]) == strong]
    if len(rows) != 1:
        return Match("", "", "", crc, sha, ambiguous=True, strong=False)
    return Match(*rows[0][:3], crc, sha, strong=strong)
