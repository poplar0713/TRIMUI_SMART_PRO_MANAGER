"""Storage tools. Analysis is read-only. A batch has one removal commit."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta
import hashlib
import os
from pathlib import Path
import shutil
import stat
from tempfile import mkdtemp
from threading import Event

from . import library, transfer
from .library import Game
from .personal import stock_stars
from .rom_formats import check_header
from .transfer import TransferError
from .zip_check import check_zip


class Cancelled(Exception):
    """The operation stopped before the final commit."""


def _check(cancel):
    if cancel and cancel.is_set():
        raise Cancelled


def _digest(path, cancel):
    hasher = hashlib.sha256()
    with path.open("rb") as src:
        while data := src.read(1024 * 1024):
            _check(cancel)
            hasher.update(data)
    return hasher.digest()


@dataclass(frozen=True)
class Candidate:
    game: Game
    reclaim: int
    played: datetime | None
    recent: bool


def _excluded(favorites, protected):
    names = {getattr(g, "rom", g).casefold() for g in favorites}
    for game in protected:
        names.update(p.casefold() for p in getattr(game, "files", (game,)))
    return names


def recommend(rows, target, finished=(), now=None, *, undated=False):
    """Prefer old, completed games. Trim surplus selections without touching the card."""
    if target <= 0:
        return []
    cutoff = (now or datetime.now()) - timedelta(days=30)
    eligible = [r for r in rows if not r.recent and (r.played < cutoff if r.played else undated)
                and r.reclaim > 0 and r.game.removable and r.game.rom not in r.game.shared]
    eligible.sort(key=lambda r: (r.game.rom not in finished, r.played is None, r.played, -r.reclaim))
    result, total = [], 0
    for row in eligible:
        if total >= target:
            break
        result.append(row)
        total += row.reclaim
    # Drop the least preferred games first if the last title alone covers the deficit.
    keep = []
    for row in reversed(result):
        if total - row.reclaim >= target:
            total -= row.reclaim
        else:
            keep.append(row)
    return list(reversed(keep))


def _eligible(game, excluded):
    return (game.removable and game.rom not in game.shared
            and all(name.casefold() not in excluded for name in game.files))


def candidates(root, games, token, favorites=(), protected=(), records=(), cancel=None):
    """Suggest the oldest *known* play dates first. Never infer zero plays."""
    transfer._check(root, token)
    excluded = _excluded(favorites, protected)
    excluded.update(name.casefold() for name in stock_stars(root, games))
    history = {r.game.rom: r for r in records}
    sizes = {}
    rows = []
    for game in games:
        _check(cancel)
        if not _eligible(game, excluded):
            continue
        for name in game.shared:
            if name not in sizes:
                sizes[name] = transfer._path(root, name).stat().st_size
        size = game.size - sum(sizes[name] for name in game.shared)
        if size > 0:
            record = history.get(game.rom)
            rows.append(Candidate(game, size, record.last_played if record else None,
                                  bool(record and record.recent_rank is not None)))
    transfer._check(root, token)
    return sorted(rows, key=lambda row: (row.played is None, row.played, row.recent, -row.reclaim))


@transfer._translate_io
def archive_batch(root, vault, games, token, favorites=(), protected=(),
                  cancel=None, progress=None):
    """Publish ordinary restorable backups before touching a single original.

    Removing games one by one would change which files appear to be shared.
    Keep the original ownership snapshot for the whole selection and use the
    same digest-checked transaction and rollback as a single-game archive.
    """
    root, vault = transfer._absolute(root), transfer._absolute(vault)
    transfer._check(root, token)
    transfer._separate(root.resolve(), vault.resolve())
    if any(library.is_card(path) for path in (vault, *vault.parents)):
        raise TransferError("unsafe", str(vault))
    excluded = _excluded(favorites, protected)
    excluded.update(name.casefold() for name in stock_stars(root, games))
    _check(cancel)
    if not games or len({g.rom.casefold() for g in games}) != len(games):
        raise TransferError("unsafe")
    for game in games:
        transfer._validate(game)
        if not _eligible(game, excluded):
            raise TransferError("shared", game.rom)
    vault.mkdir(parents=True, exist_ok=True)
    total = sum(g.size for g in games)
    if shutil.disk_usage(vault).free < total + transfer._SPACE_MARGIN:
        raise TransferError("space", str(vault))
    copied = 0
    copies = []

    def report(done, _size):
        _check(cancel)
        if progress:
            progress(copied + done, total * 2)

    for game in games:
        _check(cancel)
        transfer._check(root, token)
        copies.append(transfer.backup(root, vault, game, progress=report))
        copied += game.size

    # Older copies may have disappeared or been edited during a long batch.
    outgoing = {}
    for item in copies:
        _check(cancel)
        saved, hashes = transfer._read(item.folder)
        if saved != item:
            raise TransferError("corrupt", str(item.folder))
        for name, expected in hashes.items():
            file = transfer._path(item.root, name)
            if _digest(file, cancel).hex() != expected:
                raise TransferError("corrupt", name)
            copied += file.stat().st_size
            report(0, 0)
            if name not in item.game.shared:
                outgoing[name] = expected

    transfer._check(root, token)
    current = {g.rom: g for g in library.scan(root)}
    starred = stock_stars(root, games)
    for game in games:
        if current.get(game.rom) != game or game.rom in starred:
            raise TransferError("changed", game.rom)
    _check(cancel)
    if progress:
        progress(1, 0)  # Commit is non-interruptible.
    transfer._transaction(root, token, {}, outgoing, None)
    return copies


@dataclass(frozen=True)
class Diagnosis:
    duplicates: tuple[tuple[str, ...], ...]
    findings: dict[str, tuple[str, ...]]


def _unmatched_saves(root, games, cancel):
    known = {name.casefold() for game in games for name in game.saves}
    places = [library._RA + "saves", library._RA + "states",
              library._NDS + "backup", library._NDS + "savestates",
              library._PSP + "SAVEDATA", library._PSP + "PPSSPP_STATE"]
    places.extend(folder for _, folder, *_ in library._layouts(root))
    for folder in dict.fromkeys(places):
        _check(cancel)
        for name in library._files(root, folder):
            if name.casefold() not in known and library._save_key(name):
                yield name


def diagnose(root, games, token, cancel=None, progress=None):
    """Check file structure and find exact duplicate payloads, excluding art and saves."""
    cancel = cancel or Event()
    transfer._check(root, token)
    issues = defaultdict(list)
    by_size = defaultdict(list)
    platforms = library.systems(root)
    # Reuse the installer checks for nested references, size limits and ZIP CRCs.
    for index, game in enumerate(games):
        _check(cancel)
        if progress:
            progress(index, len(games) * 2)
        if not game.cover:
            issues["missing_art"].append(game.rom)
        try:
            path = transfer._path(root, game.rom)
            size = path.stat().st_size
            ext = path.suffix[1:].casefold()
            payload = (path,)
            if ext in library.DESCRIPTORS:
                sources, _ = transfer._install_files(path, game.system, cancel)
                payload = tuple(sources.values())
            else:
                if ext in ("zip", "gbz"):
                    reason = check_zip(path, game.system, platforms.get(game.system, ()), cancel)
                else:
                    with path.open("rb") as src:
                        reason = check_header(ext, src.read(65536), size)
                _check(cancel)
                if reason not in ("header", "zip_ok", "zip_basic", "unknown"):
                    issues["check_" + reason].append(game.rom)
                elif ext == "7z":
                    issues["seven"].append(game.rom)
            if size:
                by_size[tuple(p.stat().st_size for p in payload)].append((game.rom, payload))
        except transfer.InstallError as exc:
            issues["disc"].append(f"{game.rom}  →  {exc.detail}")
        except (TransferError, OSError):
            _check(cancel)
            transfer._check(root, token)
            issues["err_io"].append(game.rom)

    # Equal-length descriptors can refer to entirely different tracks.
    # Require equality of the full ordered sequence, not just the text file.
    matches = defaultdict(list)
    jobs = [row for group in by_size.values() if len(group) > 1 for row in group]
    for index, (rom, payload) in enumerate(jobs):
        _check(cancel)
        if progress:
            progress(len(jobs) + index, len(jobs) * 2)
        try:
            key = tuple(_digest(transfer._absolute(p), cancel) for p in payload)
            matches[key].append(rom)
        except (TransferError, OSError):
            transfer._check(root, token)
            issues["err_io"].append(rom)
    duplicates = tuple(tuple(group) for group in matches.values() if len(group) > 1)
    issues["unlinked"].extend(_unmatched_saves(root, games, cancel))
    _check(cancel)
    transfer._check(root, token)
    return Diagnosis(duplicates, {k: tuple(v) for k, v in issues.items() if v})


# Windows creates these at the drive root, including on freshly formatted cards.
_RESERVED = {"system volume information", "$recycle.bin"}


def _reserved(root, name):
    return root == root.parent and name.casefold() in _RESERVED


def _snapshot(root, cancel):
    """Include hidden and empty folders. Reject links and unsupported files."""
    directories, files = [], {}
    todo = [root]
    while todo:
        parent = todo.pop()
        _check(cancel)
        with os.scandir(transfer._absolute(parent)) as entries:
            for entry in entries:
                _check(cancel)
                if parent == root and _reserved(root, entry.name):
                    continue
                transfer._parts(entry.name)
                info = entry.stat(follow_symlinks=False)
                path = parent / entry.name
                name = path.relative_to(root).as_posix()
                if library._link(info):
                    raise TransferError("unsafe", name)
                if stat.S_ISDIR(info.st_mode):
                    todo.append(path)
                    directories.append(name)
                elif stat.S_ISREG(info.st_mode):
                    files[name] = info.st_size, info.st_mtime_ns
                else:
                    raise TransferError("unsafe", name)
    return set(directories), files


def _identity(path):
    info = transfer._absolute(path).lstat()
    if library._link(info) or not stat.S_ISDIR(info.st_mode):
        raise TransferError("unsafe", str(path))
    return info.st_dev, info.st_ino, getattr(info, "st_birthtime_ns", 0)


def _empty(dest, skip=None):
    for child in dest.iterdir():
        if child != skip and not _reserved(dest, child.name):
            raise TransferError("nonempty", str(child))


@transfer._translate_io
def migrate(root, dest, token, cancel=None, progress=None):
    """Stage and verify an SD file copy before making its folders visible."""
    root, dest = transfer._absolute(root), transfer._absolute(dest)
    transfer._check(root, token)
    transfer._separate(root.resolve(), dest.resolve())
    original = _identity(dest)
    _empty(dest)
    dirs, files = _snapshot(root, cancel)
    _check(cancel)
    transfer._check(root, token)
    if _identity(dest) != original:
        raise TransferError("changed", str(dest))
    if files:
        transfer._space(dest, {name: meta[0] for name, meta in files.items()})
    stage = Path(mkdtemp(prefix=".trimui-copy-", dir=dest))
    staging = _identity(stage)

    def verify_target():
        if _identity(dest) != original or _identity(stage) != staging:
            raise TransferError("changed", str(dest))

    def report(done, total):
        _check(cancel)
        if progress:
            progress(done, max(1, total))

    try:
        for name in sorted(dirs):
            _check(cancel)
            transfer._path(stage, name).mkdir()
        sources = {name: transfer._path(root, name) for name in files}
        if sources:
            transfer._copy(sources, stage, report, root, token)
        if _snapshot(root, cancel) != (dirs, files):
            raise TransferError("changed", str(root))
        transfer._check(root, token)
        verify_target()
        _empty(dest, skip=stage)
        _check(cancel)
    except Exception:
        # Never erase a replacement drive's staging directory on disconnect.
        verify_target()
        shutil.rmtree(stage)
        raise
    # A failure from here may leave a partial destination. Keep every file
    # available for inspection. Nothing on the original card is modified.
    if progress:
        progress(1, 0)
    try:
        # Discovery requires Roms. Publish it last so an interrupted copy
        # cannot be mistaken for a complete card on the next connection.
        for child in sorted(stage.iterdir(), key=lambda p: p.name.casefold() == "roms"):
            verify_target()
            target = transfer._path(dest, child.name)
            if os.path.lexists(target):
                raise TransferError("conflict", child.name)
            child.rename(target)
        stage.rmdir()
    except (TransferError, OSError) as exc:
        raise TransferError("partial", str(dest)) from exc
    return len(files)
