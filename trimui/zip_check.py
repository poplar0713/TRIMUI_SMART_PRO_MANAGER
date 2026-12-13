"""Read ZIP metadata and stream member CRCs without extracting any files."""
import io
from pathlib import Path, PureWindowsPath
import stat
import struct
from threading import Event
import zipfile
import zlib

from .library import _FORMATS
from .rom_formats import check_header


_MAX_DIRECTORY = 512 * 1024
_MAX_ENTRIES = 2048
_MAX_BYTES = 512 * 1024 * 1024
_CHUNK = 65536
_ARCHIVES = {"zip", "7z"}


class _Limit(Exception):
    pass


class _Reader(io.BufferedReader):
    # ZipFile reads the whole central directory before infolist() is available.
    # Bound that allocation even if the advertised entry count is incorrect.
    def read(self, size=-1):
        if size > _MAX_DIRECTORY:
            raise _Limit
        data = super().read(size if size >= 0 else _MAX_DIRECTORY + 1)
        if len(data) > _MAX_DIRECTORY:
            raise _Limit
        return data


def _unsafe(info):
    mode = stat.S_IFMT(info.external_attr >> 16)
    if info.create_system == 3 and mode not in (0, stat.S_IFREG, stat.S_IFDIR):
        return True
    for name in {info.orig_filename, info.filename}:
        if not name or name.startswith(("/", "\\")) or ":" in name or "\0" in name:
            return True
        for part in name.replace("\\", "/").split("/"):
            if part not in ("", ".") and (part.endswith((" ", ".")) or PureWindowsPath(part).is_reserved()):
                return True
    return False


def _inspect(archive, system, extensions, cancel):
    members = archive.infolist()
    if len(members) > _MAX_ENTRIES:
        return "zip_limit"
    packed = unpacked = 0
    limited = False
    for info in members:
        if cancel.is_set():
            return "cancelled"
        if _unsafe(info):
            return "zip_unsafe"
        if info.flag_bits & (1 | 64):
            return "zip_locked"
        if info.compress_type == zipfile.ZIP_STORED and info.file_size != info.compress_size:
            return "zip_broken"
        if info.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED):
            limited = True
        if info.file_size > max(8 * 1024 * 1024, 500 * info.compress_size):
            limited = True
        packed += info.compress_size
        unpacked += info.file_size
    if limited or max(packed, unpacked) > _MAX_BYTES:
        return "zip_limit"

    # ZIP-only arcade sets have game-specific chip names, not a single ROM
    # extension. A valid CRC cannot identify the arcade set or its BIOS.
    defaults = _FORMATS.get(system.upper(), "").split()
    allowed = {ext.casefold().lstrip(".") for ext in extensions} - _ARCHIVES
    if not allowed:
        allowed = set(defaults) - _ARCHIVES
    results = []
    payload = False
    for info in members:
        if cancel.is_set():
            return "cancelled"
        # Reading each member to EOF lets zipfile check its CRC, including
        # sidecars and support files which do not participate in ROM detection.
        with archive.open(info) as source:
            head = source.read(_CHUNK)
            count = len(head)
            while count < info.file_size:
                if cancel.is_set():
                    return "cancelled"
                block = source.read(_CHUNK)
                if not block:
                    return "zip_broken"
                count += len(block)
        name = info.filename.replace("\\", "/")
        if not count or info.is_dir() or name.startswith("__MACOSX/") or name.rsplit("/", 1)[-1].startswith("."):
            continue
        payload = True
        ext = Path(name).suffix.lstrip(".").casefold()
        if ext in allowed:
            results.append(check_header(ext, head, count))
    if cancel.is_set():
        return "cancelled"
    if not payload:
        return "zip_broken"
    if not results:
        return "zip_wrong" if allowed and defaults else "zip_basic"
    if len(results) > 1:
        # The emulator may pick a different member than the user intended.
        if all(code in ("invalid", "wrong") for code in results):
            return "invalid"
        return "zip_basic"
    return {"header": "zip_ok", "unknown": "zip_basic"}.get(results[0], results[0])


def check_zip(path: Path, system: str, extensions: tuple[str, ...], cancel: Event) -> str:
    """Inspect a PC archive. Unsupported methods and size limits mean incomplete verification."""
    if cancel.is_set():
        return "cancelled"
    try:
        with _Reader(path.open("rb", buffering=0)) as stream:
            if not stream.peek(4).startswith(b"PK\x03\x04"):
                return "zip_broken"
            with zipfile.ZipFile(stream) as archive:
                return _inspect(archive, system, extensions, cancel)
    except (_Limit, NotImplementedError):
        return "zip_limit"
    except (zipfile.BadZipFile, EOFError, ValueError, OverflowError, struct.error, zlib.error):
        return "zip_broken"
