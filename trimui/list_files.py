"""Metadata-only exchange and narrowly scoped edits to a stock TG5040 display cache."""
from __future__ import annotations

from contextlib import closing, contextmanager
import csv
from dataclasses import dataclass
import hashlib
import html
import io
import json
import os
from pathlib import Path
import re
import sqlite3
import tempfile
from threading import Lock
import xml.etree.ElementTree as ET

from . import library, personal, transfer
from .activity import _canonical
from .transfer import TransferError

_CACHE_LIMIT = 32 * 1024 * 1024
_CACHE_WRITE = Lock()
_TAG = re.compile(
    r"\s*(?:\((?:(?:USA|U|E|J|World|Europe|Japan|Korea|China|Australia|Asia|Brazil|"
    r"Canada|France|Germany|Italy|Spain|UK)(?:,\s*)?)+\)|"
    r"\((?:Rev(?:ision)?\s+[a-z0-9.]+|v\d+(?:\.\d+)+)\)|\[!\])\s*$", re.I)


def clean_title(title):
    """Strip only recognizable trailing region/revision tags, preserving disc numbers."""
    updated = title.strip()
    while (shorter := _TAG.sub("", updated).rstrip()) and shorter != updated:
        updated = shorter
    return updated


def _title(value):
    if (not isinstance(value, str) or not value.strip()
            or len(value.encode("utf-8")) > 240
            or re.search(r"[\x00-\x1f\x7f\ufffe\uffff]", value)):
        raise ValueError("name")
    return value.strip()


def _read_small(file, limit=_CACHE_LIMIT):
    if not file.is_file() or file.stat().st_size > limit:
        raise ValueError("file")
    with file.open("rb") as f:
        data = f.read(limit + 1)
    if len(data) > limit:
        raise ValueError("size")
    return data


def _xml_path(rom, system):
    prefix = f"Roms/{system}/"
    if not rom.startswith(prefix):
        raise ValueError("system")
    return "./" + "/".join(transfer._parts(rom[len(prefix):]))


def export_xml(names, system):
    doc = ET.Element("gameList")
    for rom, title in names.items():
        row = ET.SubElement(doc, "game")
        ET.SubElement(row, "path").text = _xml_path(rom, system)
        ET.SubElement(row, "name").text = _title(title)
    ET.indent(doc)
    return ET.tostring(doc, encoding="utf-8", xml_declaration=True)


def import_xml(path, system, allowed):
    """Only names from the selected system. Never open files pointed to by XML."""
    text = _read_small(transfer._absolute(path), 8 * 1024 * 1024).decode("utf-8-sig")
    if "\0" in text or re.search(r"<!\s*(?:ENTITY|DOCTYPE)\b", text, re.I):
        raise ValueError("declaration")
    doc = ET.fromstring(text)
    if doc.tag != "gameList" or len(doc) > 50_000:
        raise ValueError("gameList")
    known = {_xml_path(r, system)[2:].casefold(): r for r in allowed}
    updates = {}
    skipped = 0
    for node in doc.findall("game"):
        item = node.findtext("path", "").replace("\\", "/").removeprefix("./")
        name = node.findtext("name", "")
        if not item or not name.strip():
            skipped += 1
            continue
        transfer._parts(item)
        rom = known.get(item.casefold())
        if rom is None:
            skipped += 1
        elif rom in updates:
            raise ValueError("duplicate")
        else:
            updates[rom] = _title(name)
    return updates, skipped


def export_group(name, roms):
    # Keep filenames, game content, absolute paths and save data out of shared files.
    return json.dumps({"format": "trimui-collection-v1", "name": _title(name),
                       "games": sorted({personal.key(rom) for rom in roms})},
                      ensure_ascii=False, indent=2).encode()


def import_group(path, allowed):
    data = json.loads(_read_small(transfer._absolute(path), 8 * 1024 * 1024).decode("utf-8-sig"))
    if not isinstance(data, dict) or data.get("format") != "trimui-collection-v1":
        raise ValueError("format")
    name = _title(data.get("name"))
    keys = data.get("games")
    if (not isinstance(keys, list) or len(keys) > 80_000
            or any(not isinstance(v, str) or not re.fullmatch("[0-9a-f]{64}", v) for v in keys)):
        raise ValueError("members")
    by_id = {personal.key(rom): rom for rom in allowed}
    selected = {by_id[key] for key in keys if key in by_id}
    return name, selected, len(set(keys)) - len(selected)


def save_group(data, name, selected):
    """Adding a collection never replaces an existing one. Commit all members together."""
    with personal.open_db(data.path) as db:
        db.execute("INSERT INTO collections VALUES (?)", (_title(name),))
        db.executemany("INSERT INTO members VALUES(?,?)",
                       ((name.strip(), personal.key(rom)) for rom in selected))


def _safe_cell(value):
    text = str(value)
    if text.lstrip().startswith(("=", "+", "-", "@", "＝", "＋", "－", "＠")) or text.startswith(("\t", "\r", "\n")):
        return "'" + text
    return text


def export_catalog(columns, rows, as_html=False, lang="en"):
    """UTF-8 with BOM for Excel, or a self-contained static document for sharing."""
    if not as_html:
        output = io.StringIO(newline="")
        writer = csv.writer(output)
        writer.writerow(columns)
        writer.writerows([_safe_cell(v) for v in row] for row in rows)
        return output.getvalue().encode("utf-8-sig")
    out = ['<!doctype html><html lang="' + html.escape(lang) + '" dir="'
           + ('rtl' if lang == 'ar' else 'ltr') + '"><meta charset="utf-8">'
           '<meta name="viewport" content="width=device-width,initial-scale=1">'
           '<title>TRIMUI Smart Pro Manager</title><style>'
           'body{margin:4%;font:16px system-ui;background:#141521;color:#f1edf9}'
           'h1{font:700 22px monospace;color:#bbabff}table{width:100%;border-collapse:collapse}'
           'td,th{padding:12px;text-align:start;border-bottom:1px solid #414560}'
           'th{color:#68e5b3}tr:nth-child(even){background:#222639}</style>'
           '<h1>TRIMUI Smart Pro Manager</h1><table><thead><tr>']
    out.extend(f"<th>{html.escape(c)}</th>" for c in columns)
    out.append("</tr></thead><tbody>")
    for row in rows:
        out.append("<tr>" + "".join(f"<td>{html.escape(str(v))}</td>" for v in row) + "</tr>")
    out.append("</tbody></table></html>")
    return "".join(out).encode()


def _pc(root, path):
    path = transfer._absolute(path)
    transfer._separate(root.resolve(), path.resolve())
    if any(library.is_card(folder) for folder in (path, *path.parents)):
        raise TransferError("unsafe", path)
    return path


def write_new(root, path, data):
    """No export overwrites an existing file, including one created after the picker."""
    file = _pc(root, path)
    if file.exists():
        raise TransferError("conflict", file)
    with tempfile.TemporaryDirectory(dir=file.parent) as tmp:
        temp = Path(tmp) / "out"
        with temp.open("xb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        transfer._publish(temp, file)
    return file


@dataclass(frozen=True)
class CardNames:
    system: str
    digest: str
    names: dict[str, str]


def _cache(root, token, system):
    transfer._check(root, token)
    if not re.fullmatch("[a-zA-Z0-9_-]{1,48}", system):
        raise ValueError("system")
    target = transfer._path(root, f"Roms/{system}/{system}_cache7.db")
    if any(os.path.lexists(str(target) + x) for x in ("-journal", "-wal", "-shm")):
        raise TransferError("changed", target)
    return target


def _sha(data):
    return hashlib.sha256(data).hexdigest()


@contextmanager
def _stock_db(raw, system):
    # Work only on an isolated in-memory image. Do not execute SQL from a card.
    if (not raw.startswith(b"SQLite format 3\0") or raw[18:20] != b"\x01\x01"
            or not re.fullmatch("[a-zA-Z0-9_-]{1,48}", system)):
        raise ValueError("cache")
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("PRAGMA trusted_schema=OFF")
        db.execute("PRAGMA temp_store=MEMORY")
        db.deserialize(raw)
        db.setlimit(sqlite3.SQLITE_LIMIT_LENGTH, 2 * 1024 * 1024)
        table = f"{system}_roms"
        # Reject triggers, extra tables, indexes, foreign schemas and virtual tables.
        entries = db.execute("SELECT type,name,sql FROM sqlite_schema WHERE name!='sqlite_sequence'").fetchmany(2)
        if (len(entries) != 1 or entries[0][:2] != ("table", table)
                or not isinstance(entries[0][2], str)
                or not entries[0][2].upper().startswith("CREATE TABLE ")):
            raise ValueError("schema")
        cols = db.execute(f'PRAGMA table_xinfo("{table}")').fetchall()
        if (tuple(c[1] for c in cols) != ("id", "disp", "path", "imgpath", "type", "ppath",
                                         "pinyin", "cpinyin", "opinyin")
                or not cols[0][5] or any(c[6] for c in cols)
                or db.execute("PRAGMA quick_check(1)").fetchone() != ("ok",)):
            raise ValueError("schema")
        yield db, '"' + table + '"'


def _rows(db, table, roms):
    reverse = {r.casefold(): r for r in roms}
    found = {}
    duplicates = set()
    for rowid, disp, path in db.execute(f"SELECT id,disp,path FROM {table} WHERE type=0"):
        canonical = _canonical(path)
        rom = reverse.get(canonical.casefold()) if canonical else None
        if not rom or not isinstance(disp, str) or not disp.strip():
            continue
        if rom in found:
            duplicates.add(rom)
        found[rom] = (rowid, disp)
    return {rom: row for rom, row in found.items() if rom not in duplicates}


def read_names(root, token, system, roms):
    raw = _read_small(_cache(root, token, system))
    with _stock_db(raw, system) as (db, table):
        rows = _rows(db, table, roms)
    transfer._check(root, token)
    return CardNames(system, _sha(raw), {r: row[1] for r, row in rows.items()})


def _backup_dir(root, token, vault, system):
    # Keep generated paths short enough for Windows with MAX_PATH enabled.
    return _pc(root, vault / "Display Names" / personal.card_id(token)[:24] / system)


def previous_names(root, token, vault, snapshot):
    """Offer an undo only for the current, byte-identical post-edit cache."""
    _cache(root, token, snapshot.system)
    directory = _backup_dir(root, token, vault, snapshot.system)
    if not directory.is_dir():
        return {}
    backups = [p for p in directory.glob(f"{snapshot.digest[:32]}-*.db")
               if re.fullmatch(r"[0-9a-f]{32}-[0-9a-f]{64}\.db", p.name)]
    if not backups:
        return {}
    file = max((_pc(root, f) for f in backups), key=lambda p: p.stat().st_mtime_ns)
    before = _read_small(file)
    if _sha(before) != file.stem.split("-")[1]:
        raise TransferError("corrupt", file)
    with _stock_db(before, snapshot.system) as (db, table):
        rows = _rows(db, table, snapshot.names)
    return {rom: row[1] for rom, row in rows.items() if snapshot.names[rom] != row[1]}


def _stage(root, token, target, old, new):
    """Stage a sibling, verify both images immediately before atomic replacement."""
    transfer._space(target.parent, {target.name: len(new)})
    with tempfile.NamedTemporaryFile(prefix=".trimui-list-", suffix=".tmp", dir=target.parent,
                                     delete=False) as stream:
        temp = Path(stream.name)
        try:
            stream.write(new)
            stream.flush()
            os.fsync(stream.fileno())
        except OSError:
            stream.close()
            transfer._check(root, token)
            temp.unlink(missing_ok=True)
            raise
    try:
        transfer._check(root, token)
        if transfer._digest(temp) != _sha(new):
            raise TransferError("corrupt", temp)
        if (transfer._digest(target) != _sha(old) or
                any(os.path.lexists(str(target) + x) for x in ("-journal", "-wal", "-shm"))):
            raise TransferError("changed", target)
        transfer._check(root, token)
        os.replace(temp, target)
    except (OSError, TransferError):
        transfer._check(root, token)
        temp.unlink(missing_ok=True)
        raise


def _backup_cache(root, token, vault, system, old, new):
    """Keep an exact verified pre-edit image in the PC vault before staging."""
    transfer._check(root, token)
    directory = _backup_dir(root, token, vault, system)
    directory.mkdir(parents=True, exist_ok=True)
    digest = _sha(old)
    backup = _pc(root, directory / f"{_sha(new)[:32]}-{digest}.db")
    if not backup.exists():
        write_new(root, backup, old)
    if transfer._digest(backup) != digest:
        raise TransferError("corrupt", backup)
    return backup


def _commit_cache(root, token, target, old, new, backup):
    """Serialize the check-and-swap across label changes and new registrations."""
    if not _CACHE_WRITE.acquire(blocking=False):
        raise TransferError("changed", target)
    try:
        # Backup and preview may have taken time. Revalidate both paths just
        # before staging so a moved vault or new journal blocks the change.
        if _cache(root, token, target.parent.name) != target:
            raise TransferError("changed", target)
        if transfer._digest(_pc(root, backup)) != _sha(old):
            raise TransferError("corrupt", backup)
        _stage(root, token, target, old, new)
        try:
            transfer._check(root, token)
            if transfer._digest(target) != _sha(new):
                raise TransferError("corrupt", target)
        except (TransferError, OSError) as error:
            # Never roll back over a third party's changes or onto a replacement card.
            try:
                if _cache(root, token, target.parent.name) != target:
                    raise TransferError("changed", target)
                _stage(root, token, target, new, old)
                transfer._check(root, token)
                if transfer._digest(target) != _sha(old):
                    raise TransferError("corrupt", target)
            except (TransferError, OSError) as rollback:
                raise TransferError("partial", backup) from rollback
            raise TransferError("corrupt", backup) from error
    finally:
        _CACHE_WRITE.release()


@transfer._translate_io
def update_names(root, token, vault, snapshot, changes):
    """Apply only reviewed labels, preserving paths, sort keys and all other rows."""
    system = snapshot.system
    target = _cache(root, token, system)
    old = _read_small(target)
    if _sha(old) != snapshot.digest:
        raise TransferError("changed", target)
    labels = {r: _title(name) for r, name in changes.items()}
    if not labels or labels.keys() - snapshot.names.keys():
        raise ValueError("names")
    with _stock_db(old, system) as (db, table):
        rows = _rows(db, table, labels)
        for rom, name in labels.items():
            _xml_path(rom, system)
            if (rom not in rows or rows[rom][1] != snapshot.names[rom]
                    or not transfer._path(root, rom).is_file()):
                raise TransferError("changed", rom)
            db.execute(f"UPDATE {table} SET disp=? WHERE id=?", (name, rows[rom][0]))
        db.commit()
        new = db.serialize()
    with _stock_db(new, system) as (db, table):
        if {r: v[1] for r, v in _rows(db, table, labels).items()} != labels:
            raise TransferError("corrupt", target)
    backup = _backup_cache(root, token, vault, system, old, new)
    _commit_cache(root, token, target, old, new, backup)
    return backup
