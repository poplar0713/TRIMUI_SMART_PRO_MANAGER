"""Local lower bounds on launches, never a lifetime play counter."""
from __future__ import annotations

from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from threading import Lock

from .activity import Activity, Record


_lock = Lock()
_SOURCES = ("stock_order", "retroarch_order", "ppsspp_order")


def _minimum(record: Record) -> int:
    evidence = (record.recent_rank is not None or record.last_played is not None
                or record.seconds is not None or record.source is not None)
    return max(record.launches, int(evidence))


def estimate(activity: Activity) -> dict[str, int]:
    """Stateless fallback when the PC data directory isn't writable."""
    return {r.game.rom: n for r in activity.records if (n := _minimum(r))}


def _key(value: str) -> str:
    return hashlib.sha256(value.casefold().encode("utf-8")).hexdigest()


def _load(path: Path) -> tuple[list[list[str]], dict[str, list[int]]]:
    empty = [[] for _ in _SOURCES]
    try:
        with path.open("rb") as stream:
            if os.fstat(stream.fileno()).st_size > 8 * 1024 * 1024:
                return empty, {}
            data = json.load(stream)
        recent, games = data["recent"], data["games"]
        if (data["version"] == 1 and isinstance(recent, list) and isinstance(games, dict)
                and len(recent) == len(_SOURCES)
                and all(isinstance(order, list)
                        and all(re.fullmatch("[0-9a-f]{64}", key) for key in order)
                        for order in recent)
                and all(re.fullmatch("[0-9a-f]{64}", key) for key in games)
                and all(isinstance(row, list) and len(row) == 5
                        and all(type(n) is int and -1 <= n < 2**48 for n in row)
                        and min(row[:3]) >= 0 and row[3] >= 1
                        for row in games.values())):
            return recent, games
    except (FileNotFoundError, ValueError, KeyError, TypeError, RecursionError):
        pass
    return empty, {}


def _write(path: Path, recent: list[list[str]], games: dict[str, list[int]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = NamedTemporaryFile(mode="w", encoding="ascii", dir=path.parent, delete=False)
    try:
        with temp:
            json.dump({"version": 1, "recent": recent, "games": games}, temp)
            temp.flush()
            os.fsync(temp.fileno())
        os.replace(temp.name, path)
    finally:
        Path(temp.name).unlink(missing_ok=True)


def _new_rows(old: list[str], new: list[str]) -> Counter:
    """Only count extra occurrences in a prefix followed by a known sequence."""
    # Longest prefix of old matching a suffix of new, linear even with repeats.
    sequence = [*old, None, *new]
    lengths = [0] * len(sequence)
    for i in range(1, len(sequence)):
        size = lengths[i - 1]
        while size and sequence[size] != sequence[i]:
            size = lengths[size - 1]
        lengths[i] = size + (sequence[size] == sequence[i])
    overlap = lengths[-1]
    if not overlap:
        return Counter()
    return Counter(new[:-overlap]) & (Counter(new) - Counter(old))


def _compare(old: list[str], new: list[str]) -> tuple[list[str], Counter]:
    if not old:
        return new, Counter()
    if old == new or not new:
        return old, Counter()
    # A recent list can move a previously played title to the front without
    # adding any rows. Accept only a single move with all other rows intact.
    if len(old) == len(new) and new[0] != old[0] and old.count(new[0]) == 1:
        if new[1:] == [key for key in old if key != new[0]]:
            return new, Counter([new[0]])
    if not (Counter(new) - Counter(old)):
        return old, Counter()
    return new, _new_rows(old, new)


def observe(activity: Activity, directory: Path, token: tuple) -> dict[str, int]:
    """Merge a successful scan into this card's hashed PC history. Propagate I/O errors."""
    path = directory / f"observed-{_key(json.dumps(token))}.json"
    with _lock:
        previous, saved = _load(path)
        recent, changes, present = [], [], []
        for source, old in zip(_SOURCES, previous):
            current = [_key(rom) for rom in getattr(activity, source)]
            order, additions = _compare(old, current)
            recent.append(order)
            changes.append(additions)
            present.append(Counter(current))
        games = saved.copy()
        result = {}
        for record in activity.records:
            rom = record.game.rom
            key = _key(rom)
            evidence = _minimum(record)
            if not evidence and key not in saved:
                continue
            *counts, runtime, high = saved.get(key, [0, 0, 0, 1, -1])
            for i in range(len(counts)):
                counts[i] = max(present[i][key], counts[i] + changes[i][key])
            counts[0] = max(record.launches, counts[0])
            # Track each source independently. One launch can appear in the two
            # files on different scans. A reset or weaker snapshot adds nothing.
            if record.seconds is not None and record.seconds > high:
                runtime = runtime + 1 if high >= 0 else max(*counts, 1)
                high = record.seconds
            games[key] = [*counts, runtime, high]
            result[rom] = max(*counts, runtime)
        if games and (recent != previous or games != saved):
            _write(path, recent, games)
        return result
