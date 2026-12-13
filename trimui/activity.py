"""Read-only, card-local activity. Never follow a path supplied by a playlist."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta
from itertools import islice
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat

from .library import Game, _folder, _link

_LOG_ROOTS = ("RetroArch/.retroarch/playlists/logs", "RetroArch/playlists/logs")
_PLAYLISTS = ("RetroArch/content_history.lpl", "RetroArch/.retroarch/content_history.lpl")
_RECENT = "Roms/recentlist.json"
_PSP = ".config/ppsspp/PSP/SYSTEM/ppsspp.ini"
_MAX_ROWS = 20_000
_MAX_LOG = 32 * 1024
_MAX_LIST = 4 * 1024 * 1024


@dataclass(frozen=True)
class Record:
    game: Game
    seconds: int | None = None
    last_played: datetime | None = None
    launches: int = 0  # Occurrences in the launcher window, not a lifetime counter.
    recent_rank: int | None = None
    added: datetime | None = None  # Creation time on the card, not the ROM's mtime.
    source: str | None = None
    label: str | None = None


@dataclass(frozen=True)
class Activity:
    records: tuple[Record, ...]
    unmatched_logs: int = 0
    skipped: int = 0
    # Retain canonical names of uninstalled ROMs in the source lists. Otherwise
    # an uninstall/reinstall could appear to be a new launch on a later scan.
    stock_order: tuple[str, ...] = ()
    retroarch_order: tuple[str, ...] = ()
    ppsspp_order: tuple[str, ...] = ()
    invalid_dates: int = 0


def _canonical(value) -> str | None:
    """Lexically resolve Emus/<system>/../../Roms/... without touching the card."""
    if (not isinstance(value, str) or len(value) > 2048
            or re.search(r'[\0-\x1f\ud800-\udfff\ufffd]', value)):
        return None
    path = value.replace("\\", "/")
    if path.casefold().startswith("/mnt/sdcard/"):
        path = path[len("/mnt/sdcard/"):]
    elif path.startswith("/"):
        return None
    path = re.split(r"(?i)(?<=\.zip)#|(?<=\.7z)#", path, maxsplit=1)[0]
    parts = []
    for part in path.split("/"):
        if part == "..":
            if not parts:
                return None
            parts.pop()
        elif part not in {"", "."}:
            if ":" in part or part.endswith((" ", ".")):
                return None
            parts.append(part)
    if len(parts) < 3 or parts[0].casefold() not in {"roms", "best"}:
        return None
    return "/".join(parts)


def _created(root, games):
    """Group by parent so Windows can reuse FindFirstFile timestamps."""
    folders = defaultdict(set)
    for game in games:
        folder, _, name = game.rom.rpartition("/")
        if folder and not any(x in ("", ".", "..") or "\\" in x or ":" in x for x in folder.split("/")):
            folders[folder].add(name)
    result = {}
    limit = datetime.now() + timedelta(days=1)
    for folder, names in folders.items():
        try:
            if not _folder(root, folder):
                continue
            with os.scandir(root / folder) as entries:
                for entry in entries:
                    if entry.name not in names:
                        continue
                    info = entry.stat(follow_symlinks=False)
                    if _link(info) or not stat.S_ISREG(info.st_mode):
                        continue
                    birth = getattr(info, "st_birthtime", None)
                    if birth is None and os.name == "nt":
                        birth = info.st_ctime
                    if birth and birth > 0:
                        date = datetime.fromtimestamp(birth)
                        if date.year >= 2000 and date <= limit:
                            result[f"{folder}/{entry.name}"] = date
        except (OSError, ValueError, OverflowError):
            continue
    return result


def _core(name):
    """Normalize the display name, such as 'Console (Example Core)'."""
    if not isinstance(name, str):
        return ""
    if name.endswith(")") and " (" in name and not name.startswith("MAME ("):
        name = name.rsplit(" (", 1)[1][:-1]
    key = re.sub("[^a-z0-9]", "", name.casefold())
    return "mame" if key in {"mamegit", "mamecurrent", "mamearcade"} else key


def _playlist_core(row):
    name = _core(row.get("core_name"))
    if name and name != "detect":
        return name
    path = row.get("core_path")
    if isinstance(path, str):
        filename = PurePosixPath(path.replace("\\", "/")).stem.casefold()
        return _core(filename.removesuffix("_libretro"))
    return ""


class _Reader:
    """Optional sources fail independently. Bound lengths before decoding."""

    def __init__(self, root):
        self.root = root
        self.skipped = 0

    def read(self, relative, maximum=_MAX_LIST):
        path = self.root / relative
        try:
            if not _folder(self.root, relative.rsplit("/", 1)[0]):
                return ""
            info = path.lstat()
            if _link(info) or not stat.S_ISREG(info.st_mode) or info.st_size > maximum:
                self.skipped += 1
                return ""
            with path.open("rb") as source:
                raw = source.read(maximum + 1)
            if len(raw) <= maximum:
                return raw.decode("utf-8-sig", errors="replace")
        except FileNotFoundError:
            return ""
        except OSError:
            pass
        self.skipped += 1
        return ""

    def rows(self, source):
        if not source.strip():
            return []
        try:
            data = json.loads(source)
        except (ValueError, RecursionError):
            # The stock launcher writes one JSON object per line. Corruption in
            # one application's row must not discard the rest of the history.
            data = []
            for line in source.splitlines()[:_MAX_ROWS]:
                if not line.strip():
                    continue
                try:
                    data.append(json.loads(line))
                except (ValueError, RecursionError):
                    self.skipped += 1
        if isinstance(data, dict):
            data = data.get("items", [data])
        if not isinstance(data, list):
            self.skipped += 1
            return []
        return [row for row in data[:_MAX_ROWS] if isinstance(row, dict)]

    def playlist(self):
        for path in _PLAYLISTS:
            rows = self.rows(self.read(path))
            if rows:
                return rows
        return []

    def psp(self):
        section = False
        recent = {}
        for line in self.read(_PSP).splitlines()[:_MAX_ROWS]:
            line = line.strip()
            if line.startswith("["):
                section = line.casefold() == "[recent]"
            elif section and (m := re.fullmatch(r"FileName(\d{1,5})\s*=\s*(.+)", line, re.I)):
                name = _canonical(m[2].strip('"'))
                if name and name.casefold().startswith("roms/psp/"):
                    recent[int(m[1])] = name
        return [recent[i] for i in sorted(recent)]

    def logs(self):
        for folder in _LOG_ROOTS:
            try:
                if not _folder(self.root, folder):
                    continue
                # At most one directory level below logs, named after the core.
                dirs = [(folder, "")]
                remaining = _MAX_ROWS
                for directory, core in dirs:
                    with os.scandir(self.root / directory) as entries:
                        for entry in islice(entries, remaining):
                            remaining -= 1
                            info = entry.stat(follow_symlinks=False)
                            if _link(info):
                                continue
                            rel = f"{directory}/{entry.name}"
                            if not core and stat.S_ISDIR(info.st_mode):
                                dirs.append((rel, entry.name))
                            elif stat.S_ISREG(info.st_mode) and entry.name.lower().endswith(".lrtl"):
                                rows = self.rows(self.read(rel, _MAX_LOG))
                                if rows:
                                    yield core, entry.name[:-5].casefold(), rows[0]
                    if not remaining:
                        self.skipped += 1
                        return
                return
            except OSError:
                self.skipped += 1


def _runtimes(reader, games, playlist):
    """Resolve a stem against history before considering the installed library."""
    candidates = defaultdict(set)
    seen = defaultdict(set)
    by_core = defaultdict(set)
    for game in games:
        candidates[PurePosixPath(game.rom).stem.casefold()].add(game.rom.casefold())
    for path, core in playlist:
        stem = PurePosixPath(path).stem.casefold()
        seen[stem].add(path.casefold())
        if core:
            by_core[stem, core].add(path.casefold())
    unmatched = invalid_dates = 0
    limit = datetime.now() + timedelta(days=1)
    times = defaultdict(dict)
    for core, stem, row in reader.logs():
        value = row.get("runtime")
        match = re.fullmatch(r"(\d{1,8}):([0-5]\d):([0-5]\d)", value) if isinstance(value, str) else None
        if not match:
            reader.skipped += 1
            continue
        h, m, s = map(int, match.groups())
        stamp = None
        if row.get("last_played"):
            try:
                when = datetime.fromisoformat(row["last_played"])
                if when.tzinfo is None and 2000 <= when.year and when <= limit:
                    stamp = when
            except (TypeError, ValueError, OverflowError):
                pass
            if stamp is None:
                invalid_dates += 1
        # A removed game's history is stronger evidence than a coincidentally
        # identical filename on another console that is still installed.
        paths = by_core.get((stem, _core(core))) or seen.get(stem) or candidates[stem]
        if len(paths) != 1 or not paths.issubset(candidates[stem]):
            unmatched += 1
            continue
        key = next(iter(paths))
        times[key][core.casefold()] = (3600 * h + 60 * m + s, stamp)
    result = {}
    for key, logs in times.items():
        # An aggregate log at the root and per-core logs may describe the same
        # sessions. Prefer the aggregate, never add both to the displayed total.
        seconds = logs[""][0] if "" in logs else sum(seconds for seconds, _ in logs.values())
        last = max((stamp for _, stamp in logs.values() if stamp), default=None)
        result[key] = seconds, last
    return result, unmatched, invalid_dates


def read_activity(root: Path, games: list[Game]) -> Activity:
    """Return installed games in library order plus independently ordered sources.

    recent_rank prioritizes launcher history, followed by each emulator's own
    recent list and dated runtime logs. It is not a cross-emulator timestamp.
    """
    reader = _Reader(root)
    if _link(root.lstat()):
        raise ValueError("Card root cannot be a link")
    lookup = {game.rom.casefold(): game.rom for game in games}
    stock, labels = [], {}
    for row in reader.rows(reader.read(_RECENT)):
        path = _canonical(row.get("rompath"))
        if not path or row.get("type") in (3, "3"):
            continue
        key = path.casefold()
        stock.append(lookup.get(key, path))
        label = row.get("label")
        if (isinstance(label, str) and label.strip()
                and not re.search(r"[\0-\x1f\ud800-\udfff\ufffd]", label)):
            labels.setdefault(key, " ".join(label.split())[:255])
    playlist = []
    for row in reader.playlist():
        path = _canonical(row.get("path"))
        if path:
            playlist.append((path, _playlist_core(row)))

    def distinct(paths):
        order = {}
        for path in paths:
            order.setdefault(path.casefold(), lookup.get(path.casefold(), path))
        return tuple(order.values())

    ra = distinct(path for path, _ in playlist)
    psp = distinct(reader.psp())
    times, unmatched, dates = _runtimes(reader, games, playlist)
    dated = sorted((key for key in times if times[key][1]), key=lambda k: times[k][1], reverse=True)
    rank = {}
    for source, paths in (("stock", stock), ("retroarch", ra), ("ppsspp", psp), ("runtime", dated)):
        for path in paths:
            key = path.casefold()
            if key in lookup and key not in rank:
                rank[key] = len(rank), source
    launches = Counter(path.casefold() for path in stock)
    created = _created(root, games)
    records = []
    for game in games:
        key = game.rom.casefold()
        seconds, last = times.get(key, (None, None))
        index, source = rank.get(key, (None, None))
        records.append(Record(game, seconds, last, launches[key], index,
                              created.get(game.rom), source, labels.get(key)))
    return Activity(tuple(records), unmatched, reader.skipped, tuple(stock), ra, psp, dates)
