"""Read-only cache7 checks and reviewed, add-only repairs on stock cards."""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
import re
import sqlite3
import stat

from . import library, list_files as files, transfer
from .activity import _canonical
from .library import Game
from .transfer import TransferError


@dataclass(frozen=True)
class Report:
    """Only missing entries from an 'ok' report are eligible for repair.

    'no_cache' and 'unsupported' do not determine registration at all.
    """
    system: str
    digest: str = ""
    missing: tuple[Game, ...] = ()
    unsupported: tuple[Game, ...] = ()
    status: str = "ok"
    _token: tuple = field(default=(), repr=False)
    _plans: dict[str, tuple[tuple, tuple]] = field(default_factory=dict, repr=False)


def _check(cancel):
    if cancel and cancel.is_set():
        raise TransferError("cancelled")


def _registered(db, table, system, cancel):
    """Identify by card path only. Labels are editable and unrelated to membership."""
    # INSERT needs a real integer rowid and the stock field affinities. Reject
    # tables with matching column names but incompatible or dependent schemas.
    columns = db.execute(f"PRAGMA table_xinfo({table})").fetchall()
    types = ("INTEGER", "TEXT", "TEXT", "TEXT", "INTEGER", "TEXT", "TEXT", "TEXT", "TEXT")
    if (tuple(col[2] for col in columns) != types
            or db.execute(f"PRAGMA foreign_key_list({table})").fetchone()):
        raise ValueError("cache schema")
    present = set()
    prefix = f"roms/{system.casefold()}/"
    for path, kind in db.execute(f"SELECT path,type FROM {table}"):
        _check(cancel)
        if not isinstance(path, str):
            raise ValueError("cache path")
        if kind == 1:  # Category on stock cards.
            continue
        rom = _canonical(path)
        if kind != 0 or not rom or not rom.casefold().startswith(prefix):
            # A path in an unrecognized format could refer to a game under review.
            raise ValueError("cache path")
        present.add(rom.casefold())
    return present


def _plan(root, game, layout):
    """Match the launcher's stock SD path without following card-supplied paths."""
    extensions, art, emulator, config = layout
    parts = transfer._parts(game.rom)
    name = PurePosixPath(game.rom)
    # Nested games require matching category rows. Leave them to the firmware.
    if (len(parts) != 3 or parts[:2] != ["Roms", game.system] or name.name.startswith(".")
            or name.name.casefold() in library.BIOS or name.suffix[1:].casefold() not in extensions):
        raise ValueError("unsupported game")
    title = files._title(name.stem)
    info = transfer._path(root, game.rom).lstat()
    if library._link(info) or not stat.S_ISREG(info.st_mode) or not info.st_size:
        raise ValueError("invalid ROM")
    signature = (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns)
    base = "/mnt/SDCARD/"
    if emulator:
        if not re.fullmatch(r"[\w -]+", emulator):
            raise ValueError("launcher")
        base += f"Emus/{emulator}/../../"
    rom = ("/mnt/SDCARD/" if str(config.get("rompath")).startswith("/") else base) + game.rom
    if _canonical(rom) != game.rom:
        raise ValueError("ambiguous path")
    image = f"{art}/{name.stem}.png"
    if game.cover:
        cover = PurePosixPath(game.cover)
        if (str(cover.parent) in (art, str(name.parent)) and cover.stem.casefold() == name.stem.casefold()
                and cover.suffix[1:].casefold() in library.IMAGES and transfer._path(root, game.cover).is_file()):
            image = game.cover
    image = ("/mnt/SDCARD/" if str(config.get("imgpath")).startswith("/") else base) + image
    return signature, (title, rom, image, 0, ".", title, title, title)


def inspect(root, token, system, games, *, cancel=None) -> Report:
    """Check one system or a post-transfer subset. Never open the live DB in SQLite."""
    _check(cancel)
    transfer._check(root, token)
    try:
        target = files._cache(root, token, system)
        if not target.exists():
            transfer._check(root, token)
            return Report(system, status="no_cache")
        raw = files._read_small(target)
        with files._stock_db(raw, system) as (db, table):
            present = _registered(db, table, system, cancel)
        candidates = [g for g in games if g.system == system and g.rom.casefold() not in present]
        missing, unsupported, plans = [], [], {}
        if candidates:
            layout = library.install_target(root, system)
            counts = Counter(g.rom.casefold() for g in candidates)
            for game in candidates:
                _check(cancel)
                try:
                    if counts[game.rom.casefold()] > 1:
                        raise ValueError("ambiguous")
                    plans[game.rom] = _plan(root, game, layout)
                except (TransferError, OSError, ValueError):
                    unsupported.append(game)
                else:
                    missing.append(game)
        transfer._check(root, token)
        return Report(system, files._sha(raw), tuple(missing), tuple(unsupported), "ok", token, plans)
    except (TransferError, OSError, ValueError, TypeError, AttributeError, sqlite3.Error) as exc:
        if isinstance(exc, TransferError) and exc.code in ("card", "cancelled"):
            raise
        transfer._check(root, token)
        return Report(system, status="unsupported")


def _append(old, system, chosen, cancel):
    """Edit a private copy. Refuse stale or duplicate rows even with a forged selection."""
    with files._stock_db(old, system) as (db, table):
        present = _registered(db, table, system, cancel)
        for rom, (_, values) in chosen.items():
            _check(cancel)
            if rom.casefold() in present:
                raise TransferError("changed", rom)
            present.add(rom.casefold())
            db.execute(f"INSERT INTO {table} (disp,path,imgpath,type,ppath,pinyin,cpinyin,opinyin) "
                       "VALUES (?, ?, ?, ?, ?, ?, ?, ?)", values)
        db.commit()
        updated = db.serialize()
    if len(updated) > files._CACHE_LIMIT:
        raise TransferError("format", system)
    with files._stock_db(updated, system) as (db, table):
        if _registered(db, table, system, cancel) != present:
            raise TransferError("corrupt", system)
        names = files._rows(db, table, chosen)
        if any(names.get(rom, (None, None))[1] != values[0] for rom, (_, values) in chosen.items()):
            raise TransferError("corrupt", system)
    return updated


@transfer._translate_io
def repair(root, token, vault: Path, report: Report, selected=None, *, cancel=None) -> Path:
    """Register only the reviewed relative ROM paths and return the exact PC backup."""
    _check(cancel)
    transfer._check(root, token)
    if report._token != token or report.status != "ok":
        raise TransferError("changed", report.system)
    games = {g.rom: g for g in report.missing}
    wanted = set(games if selected is None else selected)
    if not wanted or not wanted.issubset(games):
        raise TransferError("changed", report.system)
    try:
        target = files._cache(root, token, report.system)
        old = files._read_small(target)
        if files._sha(old) != report.digest:
            raise TransferError("changed", target)
        layout = library.install_target(root, report.system)
        chosen = {}
        for rom, game in games.items():
            if rom not in wanted:
                continue
            _check(cancel)
            plan = _plan(root, game, layout)
            if plan != report._plans.get(rom):
                raise TransferError("changed", rom)
            chosen[rom] = plan
        new = _append(old, report.system, chosen, cancel)
        _check(cancel)
        backup = files._backup_cache(root, token, vault, report.system, old, new)
        # Cancellation has a clean boundary before the single atomic swap.
        _check(cancel)
        transfer._check(root, token)
        for rom, (signature, _) in chosen.items():
            _check(cancel)
            now = transfer._path(root, rom).lstat()
            if (now.st_dev, now.st_ino, now.st_size, now.st_mtime_ns) != signature:
                raise TransferError("changed", rom)
        _check(cancel)
        files._commit_cache(root, token, target, old, new, backup)
        return backup
    except (ValueError, TypeError, AttributeError, sqlite3.Error, FileNotFoundError) as error:
        raise TransferError("changed", report.system) from error
