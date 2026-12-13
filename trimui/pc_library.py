"""Read-only PC sources, safe archive inspection and offline library indexing."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
import hashlib
import os
from pathlib import Path
import re
from threading import Event
import zipfile
import zlib

from . import library, transfer as tx
from .zip_check import _Reader, _Limit

DEFAULT_VAULT = Path.home() / "TRIMUI Backups"
FORMATS = {code: tuple(ext.split()) for code, ext in library._FORMATS.items()}
ARCHIVE = re.compile(r"^\d{8}-\d{6}-\d{6}-[a-f0-9]{10}$")


@dataclass(frozen=True)
class LocalGame:
    path: Path
    game: library.Game
    cover: Path | None


@dataclass(frozen=True)
class Inspection:
    folder: Path
    stamp: str
    status: str
    problems: tuple[tuple[str, str], ...]


def checkpoint(cancel):
    if cancel is not None and cancel.is_set():
        raise InterruptedError


def digest(path, cancel=None):
    before = tx._signature(path)
    h = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            checkpoint(cancel)
            h.update(chunk)
    if tx._signature(path) != before:
        raise tx.TransferError("changed", path)
    return h.hexdigest()


def inspect_backup(folder, cancel=None):
    """Check every file even if one is bad. No writes to the archive or card."""
    issues = []
    checkpoint(cancel)
    try:
        item, expected = tx._read(folder)
        size = 0
        for name, want in expected.items():
            checkpoint(cancel)
            try:
                path = tx._path(item.root, name)
                if not path.is_file():
                    issues.append(("missing", name))
                elif digest(path, cancel) != want:
                    issues.append(("broken", name))
                else:
                    size += path.stat().st_size
            except InterruptedError:
                raise
            except (OSError, tx.TransferError):
                issues.append(("unreadable", name))
        if not issues and (item.game.size != size or tx._read(folder) != (item, expected)):
            issues.append(("broken", "manifest.json"))
    except InterruptedError:
        raise
    except (OSError, tx.TransferError):
        issues.append(("unreadable", "manifest.json"))
    status = issues[0][0] if issues else "verified"
    return Inspection(folder, datetime.now().isoformat(timespec="seconds"), status, tuple(issues))


def archives(vault):
    """Include recognizable incomplete/damaged archives, not save history or staging."""
    if vault.is_dir():
        for folder in sorted(vault.iterdir(), reverse=True):
            if folder.name.startswith(".") or folder.name == "Save History":
                continue
            if (not library._link(folder.lstat()) and folder.is_dir()
                    and ((folder / "manifest.json").exists() or ARCHIVE.fullmatch(folder.name)
                         or (folder / "files" / "Roms").is_dir())):
                yield folder


def audit(vault, cancel, report):
    folders = list(archives(tx._absolute(vault)))
    results = []
    for number, folder in enumerate(folders, 1):
        results.append(inspect_backup(folder, cancel))
        report(number, len(folders))
    return results


def _overlap(first, second):
    return first.is_relative_to(second) or second.is_relative_to(first)


def _on_card(path):
    return any(library.is_card(p) for p in (path, *path.parents))


def validate_vault(path, sources=(), root=None) -> Path:
    """Check a proposed backup destination without creating it or opening PC sources."""
    path = Path(os.path.normpath(path))
    if not path.is_absolute():
        raise tx.TransferError("unsafe", path)
    if root and _overlap(path, Path(root)):
        raise tx.TransferError("card_folder", path)
    # A registered game or folder can be on an unplugged drive.
    for raw in sources:
        source = Path(os.path.normpath(raw))
        if _overlap(path, source):
            raise tx.TransferError("folder_overlap", source)
    try:
        path = tx._absolute(path)
        existing = next((p for p in (path, *path.parents) if p.exists()), None)
        if not existing or not existing.is_dir():
            raise tx.TransferError("unsafe", path)
        if _on_card(existing):
            raise tx.TransferError("card_folder", path)
        if not path.name:
            raise tx.TransferError("unsafe", path)
    except (OSError, ValueError) as exc:
        raise tx.TransferError("unsafe", path) from exc
    return path


def validate_source(path, vault, *, explain=False):
    path = tx._absolute(path)
    vault = tx._absolute(vault)
    if _overlap(path, vault):
        if explain:
            raise tx.TransferError("folder_overlap", path)
        raise tx.TransferError("unsafe", vault)
    if not path.exists():
        raise tx.TransferError("unsafe", path)
    if _on_card(path):
        raise tx.TransferError("card_folder" if explain else "unsafe", path)
    if not path.name:
        raise tx.TransferError("unsafe", path)
    return path


def expand(paths, cancel=None):
    """Enumerate explicit selections or directories and collapse referenced disc tracks."""
    unique = {}
    for path in paths:
        checkpoint(cancel)
        path = tx._absolute(path)
        if not path.is_dir():
            unique[path] = None
            continue
        for parent, dirs, files in os.walk(path):
            checkpoint(cancel)
            here = Path(parent)
            dirs[:] = sorted(d for d in dirs if not d.startswith(".")
                             and not library._link((here / d).lstat()))
            for name in sorted(files, key=str.casefold):
                p = here / name
                if (not name.startswith(".") and name.casefold() not in library.BIOS
                        and tx._extension(p) in library._KNOWN and not library._link(p.lstat())):
                    unique[p] = None
    children = set()
    for p in unique:
        if tx._extension(p) in library.DESCRIPTORS:
            try:
                files, _ = tx._install_files(p, "PS", cancel or Event())
                children.update(f for f in files.values() if f != p)
            except (tx.TransferError, OSError, ValueError):
                pass  # Keep the parent visible with its own blocking error.
    return [p for p in unique if p not in children]


def guess(path, formats, preferred=""):
    ext = tx._extension(path)
    choices = [c for c, supported in formats.items() if ext in supported]
    if preferred in choices:
        return preferred
    if not choices:
        return ""
    inner = ext
    if ext == "zip":
        try:
            with _Reader(path.open("rb", buffering=0)) as stream, zipfile.ZipFile(stream) as archive:
                members = {tx._extension(Path(n)) for n in archive.namelist()} & library._KNOWN
                if len(members) == 1:
                    inner = members.pop()
                    choices = [c for c in choices if inner in formats[c]] or choices
        except (OSError, ValueError, zipfile.BadZipFile, _Limit, zlib.error, OverflowError):
            return ""
    parent = path.parent.name.casefold()
    for code in choices:
        if code.casefold() == parent:
            return code
    if inner.upper() in choices:
        return inner.upper()
    # Ambiguous archives, optical discs and raw BIN images need a decision.
    if inner in ("zip", "7z", "bin", "iso", "chd", "cue", "m3u", "pbp"):
        return ""
    return choices[0] if len(choices) == 1 else ""


def find_cover(p):
    for ext in library.IMAGES:
        candidate = p.with_suffix("." + ext)
        if candidate.is_file() and not library._link(candidate.lstat()):
            return candidate


def read_library(vault, sources):
    backups = tx.backups(vault)
    games, errors, seen = [], [], set()
    for raw, preferred in sources:
        try:
            source = validate_source(Path(raw), vault)
            for path in expand([source]):
                if path in seen:
                    continue
                seen.add(path)
                system = guess(path, FORMATS, preferred) or "?"
                rom = f"Roms/{system}/{path.name}"
                game = library.Game(path.stem, system, rom, None, (rom,), (),
                                    path.stat().st_size, False)
                games.append(LocalGame(path, game, find_cover(path)))
        except (OSError, ValueError, tx.TransferError):
            errors.append(str(raw))
    valid = {b.folder for b in backups}
    broken = [p for p in archives(vault) if p not in valid]
    return backups, games, errors, broken
