"""Find covers without uploading a library. Only explicitly selected art is published."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from difflib import SequenceMatcher
import hashlib
from http.client import HTTPException
import json
from pathlib import Path, PurePosixPath
import re
import sqlite3
from tempfile import NamedTemporaryFile, TemporaryDirectory
import time
import unicodedata
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import HTTPRedirectHandler, Request, build_opener

from PySide6.QtCore import QBuffer, QIODevice, QStandardPaths, Qt
from PySide6.QtGui import QImage, QImageReader

from . import identify, library, transfer


# Repository names from https://github.com/libretro-thumbnails/libretro-thumbnails
REPOS = {
    "ATARI2600": "Atari_-_2600", "ATARI7800": "Atari_-_7800", "LYNX": "Atari_-_Lynx",
    "DC": "Sega_-_Dreamcast", "SS": "Sega_-_Saturn", "GG": "Sega_-_Game_Gear",
    "MD": "Sega_-_Mega_Drive_-_Genesis", "MS": "Sega_-_Master_System_-_Mark_III",
    "FC": "Nintendo_-_Nintendo_Entertainment_System",
    "SFC": "Nintendo_-_Super_Nintendo_Entertainment_System",
    "GB": "Nintendo_-_Game_Boy", "GBC": "Nintendo_-_Game_Boy_Color",
    "GBA": "Nintendo_-_Game_Boy_Advance", "NDS": "Nintendo_-_Nintendo_DS",
    "N64": "Nintendo_-_Nintendo_64", "WS": "Bandai_-_WonderSwan",
    "NGP": "SNK_-_Neo_Geo_Pocket", "NEOGEO": "SNK_-_Neo_Geo",
    "PCE": "NEC_-_PC_Engine_-_TurboGrafx_16", "PS": "Sony_-_PlayStation",
    "PSP": "Sony_-_PlayStation_Portable", "MAME": "MAME", "MAME2003PLUS": "MAME",
    **dict.fromkeys(("CPS1", "CPS2", "CPS3", "ARCADE", "FBNEO", "PGM"), "FBNeo_-_Arcade_Games"),
}
KINDS = {"box": "Named_Boxarts", "title": "Named_Titles", "screen": "Named_Snaps",
         "logo": "Named_Logos"}
_LIMIT = 12 * 1024 * 1024


@dataclass(frozen=True)
class Candidate:
    origin: str  # 'sd', 'pc', or an online KINDS key
    name: str
    repo: str = ""
    blob: str = ""


def _title(name):
    return PurePosixPath(name).stem


def key(name):
    text = unicodedata.normalize("NFKC", _title(name)).casefold()
    text = re.sub(r"\([^)]*\)|\[[^\]]*\]", "", text)
    return "".join(c for c in text if c.isalnum())


def _locations(root, games):
    """Follow the scanner's configured Imgs directory and mirrored subfolders."""
    layouts = {folder: art for _, folder, _, art in library._layouts(root)}
    for game in games:
        parts = game.rom.split("/")
        base = 3 if parts[0] == "Best" else 2
        folder = "/".join(parts[:base])
        if folder in layouts:
            art = layouts[folder]
            dest = str(PurePosixPath(art, *parts[base:]).with_suffix(".png"))
            yield game, art, dest


def local_matches(root, games, token=None):
    """No writes or requests. Suggest only unused, unambiguous images."""
    token = token or transfer.card_token(root)
    transfer._check(root, token)
    used = {f.casefold() for g in games for f in g.files}
    by_dir = defaultdict(lambda: defaultdict(list))
    for game, art, _ in _locations(root, games):
        if not game.cover:
            by_dir[art][key(game.rom)].append(game.rom)
    found = {}
    for art, titles in by_dir.items():
        possible = defaultdict(list)
        for path, size in library._files(root, art).items():
            if (path.casefold() not in used and 0 < size <= _LIMIT
                    and path.rsplit(".", 1)[-1].casefold() in library.IMAGES
                    and library._save_key(path) is None):
                name = key(path)
                if name and len(titles.get(name, ())) == 1:
                    possible[name].append(path)
        for name, paths in possible.items():
            if len(paths) == 1:
                found[titles[name][0]] = Candidate("sd", paths[0])
    transfer._check(root, token)
    return token, found


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _fetch_once(url, limit):
    request = Request(url, headers={"User-Agent": "TRIMUI-Smart-Pro-Manager"})
    try:
        with build_opener(_NoRedirect).open(request, timeout=10) as response:
            body = response.read(limit + 1)
            if response.status != 200 or len(body) > limit:
                raise ValueError("response")
            return body
    except HTTPError as exc:
        exc.close()
        raise
    except HTTPException as exc:
        raise OSError("response") from exc


def _fetch(url, limit):
    # Retry a transient failure once. Respect rate limits, never retry a denied request.
    try:
        return _fetch_once(url, limit)
    except HTTPError as exc:
        if exc.code not in (502, 503, 504) or (exc.headers or {}).get("Retry-After"):
            raise
    except OSError:
        pass
    time.sleep(.35)
    return _fetch_once(url, limit)


def _tree(repo, ref):
    url = f"https://api.github.com/repos/libretro-thumbnails/{repo}/git/trees/{ref}"
    data = json.loads(_fetch(url, 24 * 1024 * 1024))
    if data["truncated"] or not isinstance(data["tree"], list):
        raise ValueError("Incomplete artwork index")
    return data["tree"]


def _image_name(name):
    return (isinstance(name, str) and len(name) <= 255 and name.lower().endswith(".png")
            and not re.search(r"[\\/\x00-\x1f]", name))


def _index(rows, repo, kind):
    result = defaultdict(list)
    for name, sha in rows:
        if (_image_name(name) and isinstance(sha, str) and re.fullmatch("[a-f0-9]{40}", sha)
                and (match := key(name))):
            result[match].append(Candidate(kind, name, repo, sha))
    return dict(result)


def _cache_file(repo, folder):
    cache = Path(QStandardPaths.writableLocation(QStandardPaths.CacheLocation))
    return cache / "art-index-v1" / f"{repo}-{folder}.json"


def catalog(system, kind, *, cache=False):
    """Two small tree lookups rather than one search or request per game."""
    repo = REPOS[system.upper()]
    folder = KINDS[kind]
    if cache:
        file = _cache_file(repo, folder)
        try:
            age = time.time() - file.stat().st_mtime
            if 0 <= age < 7 * 86400:
                with file.open("rb") as fh:
                    data = json.loads(fh.read(16 * 1024 * 1024))
                if isinstance(data, list) and (cached := _index(data, repo, kind)):
                    return cached
        except (OSError, TypeError, ValueError, RecursionError):
            pass
    tree = next((f["sha"] for f in _tree(repo, "master")
                 if f["type"] == "tree" and f["path"] == folder), "")
    rows = []
    if re.fullmatch("[a-f0-9]{40}", tree):
        for entry in _tree(repo, tree):
            name = entry["path"]
            if (entry["type"] == "blob" and _image_name(name)
                    and 0 < entry["size"] <= _LIMIT
                    and re.fullmatch("[a-f0-9]{40}", entry["sha"])):
                rows.append((name, entry["sha"]))
    if cache and rows:
        temp = None
        try:
            file.parent.mkdir(exist_ok=True, parents=True)
            with NamedTemporaryFile("w", encoding="utf-8", dir=file.parent, delete=False) as out:
                temp = Path(out.name)
                json.dump(rows, out, ensure_ascii=False)
            temp.replace(file)
        except OSError:
            if temp:
                try:
                    temp.unlink(missing_ok=True)
                except OSError:
                    pass
    return _index(rows, repo, kind)


def alternatives(index, rom):
    name = _title(rom).casefold()
    tags = set(re.findall(r"\(([^)]+)\)", name))

    def rank(item):
        other = _title(item.name).casefold()
        return (other != name, -len(tags.intersection(re.findall(r"\(([^)]+)\)", other))), other)

    return sorted(index.get(key(rom), ()), key=rank)


def _similar(prefixes, query):
    """Bound fuzzy comparisons even on large arcade catalogues. Never auto-approve."""
    title = key(query)
    if not 6 <= len(title) <= 120:
        return []
    digits = re.findall(r"\d+", title)
    scores = []
    for other, covers in prefixes[title[:3]][:100]:
        if abs(len(title) - len(other)) > 5 or digits != re.findall(r"\d+", other):
            continue
        ratio = SequenceMatcher(None, title, other).ratio()
        if ratio >= .87:
            scores.extend((ratio, art) for art in covers[:3])
    return [art for _, art in sorted(scores, key=lambda row: -row[0])[:6]]


def find_all(root, token, games, kind, cancel, progress):
    """Fetch one index per supported system. Keep successes if another system fails."""
    transfer._check(root, token)
    platforms = defaultdict(list)
    for game in games:
        if game.system.upper() in REPOS and not game.cover:
            platforms[game.system.upper()].append(game)
    try:
        known = identify.catalogues()
    except (OSError, sqlite3.Error):
        known = {}
    found, certain, failed = {}, {}, {}
    for pos, (code, subset) in enumerate(sorted(platforms.items())):
        if cancel.is_set():
            break
        progress(pos, len(platforms))
        try:
            index = catalog(code, kind, cache=True)
        except (OSError, TypeError, KeyError, ValueError, RecursionError) as exc:
            failed[code] = exc
            continue
        prefixes = defaultdict(list)
        for name, items in index.items():
            prefixes[name[:3]].append((name, items))
        for game in subset:
            if cancel.is_set():
                break
            rom = game.rom
            query, confident = rom, True
            if code in known:
                path = transfer._path(root, rom)
                match = identify.identify(path, code, cancel=cancel)
                if match and not match.ambiguous and match.system == code:
                    query = re.sub(r"[/\\]", "_", match.title) + ".png"
                    confident = match.strong
                elif match:
                    confident = False
            options = alternatives(index, query)
            if not options and query != rom:
                options = alternatives(index, rom)
            if not options:
                options = _similar(prefixes, query)
            if options:
                found[rom] = options
                if confident and _title(query).casefold() == _title(options[0].name).casefold():
                    certain[rom] = options[0]
    transfer._check(root, token)
    return found, certain, failed


def load(root: Path, token, source: Candidate):
    if source.origin in ("pc", "sd"):
        if source.origin == "sd":
            transfer._check(root, token)
            path = transfer._path(root, source.name)
        else:
            path = transfer._absolute(Path(source.name))
        if not path.is_file() or path.suffix[1:].casefold() not in library.IMAGES:
            raise ValueError("image")
        with path.open("rb") as f:
            data = f.read(_LIMIT + 1)
    else:
        if source.repo not in REPOS.values() or not _image_name(source.name):
            raise ValueError("source")
        folder = KINDS[source.origin]
        url = (f"https://raw.githubusercontent.com/libretro-thumbnails/{source.repo}/"
               f"master/{folder}/{quote(source.name, safe='')}")
        data = _fetch(url, _LIMIT)
        # Match the exact Git tree entry, including if master moved after preview.
        blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data, usedforsecurity=False)
        if blob.hexdigest() != source.blob:
            raise ValueError("changed")
    if not 0 < len(data) <= _LIMIT:
        raise ValueError("size")
    buf = QBuffer()
    buf.setData(data)
    buf.open(QIODevice.ReadOnly)
    reader = QImageReader(buf)
    if bytes(reader.format()) not in (b"png", b"jpeg", b"bmp", b"webp"):
        raise ValueError("format")
    size = reader.size()
    if size.isEmpty() or size.width() * size.height() > 32_000_000:
        raise ValueError("dimensions")
    reader.setAutoTransform(True)
    image = reader.read()
    if image.isNull():
        raise ValueError("decode")
    if image.width() > 540 or image.height() > 400:
        image = image.scaled(540, 400, Qt.KeepAspectRatio, Qt.SmoothTransformation)
    return image, hashlib.sha256(data).digest()


@transfer._translate_io
def apply(root, token, choices, cancelled, progress):
    """Stage selected images on PC. Publish additions using the existing rollback logic."""
    transfer._check(root, token)
    with TemporaryDirectory(prefix="trimui-art-") as tmp:
        stage = Path(tmp)
        transfer._separate(root, stage)
        prepared = {}
        for pos, (rom, (source, preview_hash)) in enumerate(choices.items()):
            if cancelled.is_set():
                return set()
            progress(pos, len(choices))
            try:
                image, digest = load(root, token, source)
            except (ValueError, OSError):
                continue
            if preview_hash is not None and digest != preview_hash:
                continue
            path = stage / f"{pos}.png"
            if not image.save(str(path), "PNG"):
                raise transfer.TransferError("io")
            prepared[rom] = path
        if not prepared or cancelled.is_set():
            return set()

        # Re-scan once after potentially long downloads. Never replace even a
        # newly added image, or attach a flat image to multiple games by mistake.
        transfer._check(root, token)
        games = library.scan(root)
        locations = list(_locations(root, games))
        owners = Counter()
        for game, folder, dest in locations:
            # A disc playlist also owns images named after its individual tracks.
            prefix = 3 if game.rom.startswith("Best/") else 2
            associated = {dest.casefold()}
            for file in game.files:
                if file in game.saves or file.split("/")[:prefix] != game.rom.split("/")[:prefix]:
                    continue
                if file.rsplit(".", 1)[-1].casefold() in library.IMAGES:
                    continue
                path = PurePosixPath(folder, *file.split("/")[prefix:]).with_suffix(".png")
                associated.add(str(path).casefold())
                associated.add(f"{folder}/{path.name}".casefold())
            owners.update(associated)
        incoming, applied = {}, set()
        for game, _, dest in locations:
            if game.rom not in prepared or game.cover or owners[dest.casefold()] != 1:
                continue
            transfer._validate(game)
            if transfer._path(root, dest).exists():
                continue
            incoming[dest] = prepared[game.rom]
            applied.add(game.rom)
        if not incoming or cancelled.is_set():
            return set()
        progress(len(choices), len(choices))
        transfer._transaction(root, token, incoming, {}, None)
        return applied
