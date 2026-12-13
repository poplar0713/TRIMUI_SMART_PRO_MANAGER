"""Card-specific PC metadata. Keep ROM paths and game records immutable."""
from __future__ import annotations

from contextlib import closing, contextmanager
from dataclasses import dataclass, field
from datetime import date, timedelta
import hashlib
import json
from pathlib import Path
import sqlite3

from .activity import _canonical, _Reader


def card_id(token):
    return hashlib.sha256(json.dumps(token).encode()).hexdigest()


def stock_stars(root, games):
    reader = _Reader(root)
    keys = {path.casefold() for row in reader.rows(reader.read("Roms/favourite2.json"))
            if (path := _canonical(row.get("rompath")))}
    return {game.rom for game in games if game.rom.casefold() in keys}


@dataclass(frozen=True)
class Note:
    alias: str = ""
    memo: str = ""
    rating: int = 0
    completed: bool = False
    starred: bool = False


@dataclass
class Shelf:
    stock: set = field(default_factory=set)
    groups: dict = field(default_factory=dict)
    notes: dict = field(default_factory=dict)
    # (date of observation, game key, increase in runtime, increase in launch count)
    changes: list = field(default_factory=list)

    def starred(self, rom):
        return rom in self.stock or bool(self.notes.get(rom) and self.notes[rom].starred)

    def period(self, games, days, today=None):
        today = today or date.today()
        start = today - timedelta(days=days-1)
        lookup = {key(game.rom): game.rom for game in games}
        totals = {}
        for stamp, code, seconds, count in self.changes:
            if code in lookup and start.isoformat() <= stamp <= today.isoformat():
                rom = lookup[code]
                s, n = totals.get(rom, (0, 0))
                totals[rom] = s + seconds, n + count
        return totals


def key(rom):
    return hashlib.sha256(rom.casefold().encode("utf-8")).hexdigest()


@contextmanager
def open_db(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(path, timeout=1)) as db, db:
        db.execute("PRAGMA trusted_schema=off")
        db.execute("PRAGMA foreign_keys=on")
        yield db


class LibraryData:
    def __init__(self, directory, token):
        self.path = directory / f"library-{card_id(token)}.sqlite3"

    def load(self, history, counts, stock, today=None, *, offline=()):
        result = Shelf(stock)
        today = today or date.today()
        records = history.records if history is not None else ()
        known = {key(r.game.rom): r.game.rom for r in records}
        known.update({key(p): p for p in offline})
        with open_db(self.path) as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS notes (
                  game TEXT PRIMARY KEY, alias TEXT, memo TEXT, rating INTEGER,
                  completed INTEGER, starred INTEGER);
                CREATE TABLE IF NOT EXISTS collections (name TEXT PRIMARY KEY);
                CREATE TABLE IF NOT EXISTS members (
                  collection TEXT REFERENCES collections(name) ON DELETE CASCADE ON UPDATE CASCADE,
                  game TEXT, PRIMARY KEY(collection, game));
                CREATE TABLE IF NOT EXISTS baseline (game TEXT PRIMARY KEY, seconds INTEGER, launches INTEGER);
                CREATE TABLE IF NOT EXISTS daily (stamp TEXT, game TEXT, seconds INTEGER, launches INTEGER,
                  PRIMARY KEY(stamp, game));
            """)
            for code, *fields in db.execute("SELECT * FROM notes"):
                if code in known:
                    result.notes[known[code]] = Note(*fields)
            for name, in db.execute("SELECT name FROM collections ORDER BY name COLLATE NOCASE"):
                result.groups[name] = set()
            for name, code in db.execute("SELECT collection,game FROM members"):
                if code in known and name in result.groups:
                    result.groups[name].add(known[code])
            # An initial scan is a baseline, never attribute existing play to today.
            previous = {k: (s, n) for k, s, n in db.execute("SELECT * FROM baseline")}
            for record in records:
                rom = record.game.rom
                code = key(rom)
                seconds, count = record.seconds, counts.get(rom)
                if seconds is None and count is None:
                    continue
                s, n = previous.get(code, (None, None))
                ds = max(0, seconds-s) if s is not None and seconds is not None else 0
                dn = max(0, count-n) if n is not None and count is not None else 0
                if ds or dn:
                    db.execute("""INSERT INTO daily VALUES(?,?,?,?) ON CONFLICT(stamp,game)
                               DO UPDATE SET seconds=seconds+excluded.seconds,
                               launches=launches+excluded.launches""", (today.isoformat(), code, ds, dn))
                # Missing or reset counters must not generate spurious increments later.
                new = tuple(a if b is None or (a is not None and a > b) else b
                            for a, b in ((s, seconds), (n, count)))
                if (s, n) != new:
                    db.execute("INSERT OR REPLACE INTO baseline VALUES(?,?,?)", (code, *new))
            result.changes = list(db.execute("SELECT * FROM daily WHERE stamp>=?",
                                             ((today-timedelta(days=364)).isoformat(),)))
        return result

    def edit(self, rom, note, groups):
        with open_db(self.path) as db:
            code = key(rom)
            if note == Note():
                db.execute("DELETE FROM notes WHERE game=?", (code,))
            else:
                db.execute("INSERT OR REPLACE INTO notes VALUES(?,?,?,?,?,?)",
                           (code, note.alias, note.memo, note.rating, note.completed, note.starred))
            db.execute("DELETE FROM members WHERE game=?", (code,))
            db.executemany("INSERT INTO members VALUES(?,?)", ((name, code) for name in groups))

    def change_group(self, old, new):
        with open_db(self.path) as db:
            if new is None:
                db.execute("DELETE FROM collections WHERE name=?", (old,))
            elif not old:
                db.execute("INSERT INTO collections VALUES(?)", (new,))
            else:
                db.execute("UPDATE collections SET name=? WHERE name=?", (new, old))

    def members(self, name, added, removed):
        # Preserve membership while a game is archived on the PC.
        with open_db(self.path) as db:
            db.executemany("DELETE FROM members WHERE collection=? AND game=?",
                           ((name, key(rom)) for rom in removed))
            db.executemany("INSERT OR IGNORE INTO members VALUES(?,?)",
                           ((name, key(rom)) for rom in added))
