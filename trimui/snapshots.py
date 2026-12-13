"""Incremental, per-card save history in the user's PC vault.

Each distinct file is stored once. A slot's history is published only after all
new objects are read back and the same card is still mounted.
"""
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
import re
import shutil
from tempfile import mkdtemp

from . import transfer as tx
from .library import is_card
from .personal import card_id, open_db


@dataclass(frozen=True)
class Version:
    stamp: str
    name: str
    rom: str
    rom_hash: str
    digest: str
    size: int
    shared: bool


def location(vault, token):
    return tx._path(tx._absolute(vault), "Save History/" + card_id(token))


def _object(base, digest):
    if not re.fullmatch("[0-9a-f]{64}", digest):
        raise tx.TransferError("corrupt")
    return tx._path(base, "objects/" + digest)


def versions(vault, token):
    path = tx._path(location(vault, token), "history.db")
    if not path.is_file():
        return []
    with open_db(path) as db:
        if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='revisions'").fetchone():
            return []
        return [Version(*row) for row in db.execute("SELECT * FROM revisions ORDER BY rowid DESC")]


def capture(root, token, games, vault):
    tx._check(root, token)
    base = location(vault, token)
    tx._separate(tx._absolute(root), tx._absolute(vault))
    if any(is_card(parent) for parent in (base, *base.parents)):
        raise tx.TransferError("unsafe", vault)
    path = tx._path(base, "history.db")
    slots = {}
    for game in games:
        if game.saves:
            tx._validate(game)
            for name in game.saves:
                slots.setdefault(name, game)
    if not slots:
        return 0
    with open_db(path) as db:
        db.execute("""CREATE TABLE IF NOT EXISTS revisions(
                   stamp TEXT, name TEXT, rom TEXT, rom_hash TEXT, digest TEXT,
                   size INTEGER, shared INTEGER)""")
        db.execute("BEGIN IMMEDIATE")
        previous = {name: (rom, game_id, digest, shared) for name, rom, game_id, digest, shared
                    in db.execute("SELECT name,rom,rom_hash,digest,shared FROM revisions ORDER BY rowid")}
        stamp = datetime.now().astimezone().isoformat(timespec="seconds")
        rom_hashes, count = {}, 0
        staged = Path(mkdtemp(prefix=".snapshot-", dir=base))
        try:
            for name, game in slots.items():
                tx._check(root, token)
                src = tx._path(root, name)
                before = tx._signature(src)
                digest = tx._digest(src)
                if tx._signature(src) != before:
                    raise tx.TransferError("changed", name)
                obj = _object(base, digest)
                if obj.exists():
                    if tx._digest(obj) != digest:
                        raise tx.TransferError("corrupt", obj)
                else:
                    tx._copy({digest: src}, staged, None, root, token, {digest: digest})
                    tx._publish(staged / digest, obj)
                shared = name in game.shared
                if not shared and game.rom not in rom_hashes:
                    rom = tx._path(root, game.rom)
                    signature = tx._signature(rom)
                    rom_hashes[game.rom] = tx._digest(rom)
                    if tx._signature(rom) != signature:
                        raise tx.TransferError("changed", game.rom)
                game_id = rom_hashes.get(game.rom, "") if not shared else ""
                if previous.get(name) == (game.rom, game_id, digest, shared):
                    continue
                db.execute("INSERT INTO revisions VALUES(?,?,?,?,?,?,?)",
                           (stamp, name, game.rom, game_id, digest, before[0], shared))
                count += 1
            tx._check(root, token)
        finally:
            shutil.rmtree(staged, ignore_errors=True)
        return count


def restore(root, token, vault, version, progress=None):
    """Restore an existing unshared slot after verifying both ROM and backup."""
    tx._check(root, token)
    tx._separate(tx._absolute(root), tx._absolute(vault))
    game = tx._current(root, version.rom)
    tx._validate(game)
    name = version.name
    if (version.shared or name in game.shared or name not in game.saves
            or tx._digest(tx._path(root, game.rom)) != version.rom_hash):
        raise tx.TransferError("conflict", name)
    obj = _object(location(vault, token), version.digest)
    if not obj.is_file() or tx._digest(obj) != version.digest:
        raise tx.TransferError("corrupt", name)
    tx._check(root, token)
    tx._receive(root, token, {name: obj}, {name: version.digest},
                progress, game, vault, overwrite_saves=True)


def export(root, token, vault, version, dest, progress=None):
    tx._check(root, token)
    dest = tx._absolute(dest)
    tx._separate(tx._absolute(root), dest)
    obj = _object(location(vault, token), version.digest)
    if dest.exists() or dest.is_relative_to(location(vault, token)):
        raise tx.TransferError("conflict", dest)
    stage = Path(mkdtemp(prefix=".export-", dir=dest.parent))
    try:
        tx._copy({"save": obj}, stage, progress, root, token, {"save": version.digest})
        tx._publish(stage / "save", dest)
    finally:
        shutil.rmtree(stage, ignore_errors=True)
