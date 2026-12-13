"""Read a TRIMUI SD card without modifying it or trusting its launcher caches."""

from __future__ import annotations

import json
import os
import re
import stat
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from pathlib import Path, PurePosixPath


@dataclass(frozen=True)
class Game:
    title: str
    system: str
    rom: str
    cover: str | None
    files: tuple[str, ...]
    saves: tuple[str, ...]
    size: int
    removable: bool
    shared: tuple[str, ...] = ()


IMAGES = ("png", "jpg", "jpeg", "webp", "bmp")
DESCRIPTORS = frozenset({"cue", "gdi", "m3u", "toc"})
_TRACKS = set("bin img raw iso wav mp3 ogg flac aiff ape".split())
_DISCS = DESCRIPTORS | _TRACKS | set("chd pbp mdf cbn cdi cso".split())
_FORMATS = {
    "ARCADE": "zip", "ATARI2600": "a26 bin zip 7z", "ATARI7800": "a78 bin zip 7z",
    "CPS1": "zip", "CPS2": "zip", "CPS3": "zip", "FBNEO": "zip 7z",
    "MAME": "zip 7z", "MAME2003PLUS": "zip 7z", "NEOGEO": "zip", "PGM": "zip",
    "DC": "chd cdi gdi cue m3u zip", "SS": "chd cue m3u iso bin",
    "FC": "nes fds unf unif zip", "GB": "gb gbc zip", "GBC": "gb gbc zip",
    "GBA": "gba agb gbz zip", "GG": "gg sms zip 7z", "MD": "bin gen md smd 32x zip",
    "MS": "sms rom gg sg zip", "N64": "n64 z64 v64 zip 7z", "NDS": "nds zip",
    "NGP": "ngp ngc zip", "PCE": "pce cue zip chd",
    "PS": "bin cue img mdf pbp toc cbn m3u chd", "PSP": "iso cso pbp chd",
    "SFC": "smc fig sfc gd3 gd7 dx2 bsx swc zip", "WS": "wsc ws zip",
}
_KNOWN = {ext for formats in _FORMATS.values() for ext in formats.split()}
BIOS = frozenset({"neogeo.zip", "pgm.zip", "qsound.zip", "qsound_hle.zip", "awbios.zip",
                  "naomi.zip", "konamigx.zip", "stvbios.zip", "skns.zip"})
_SAVE = re.compile(
    r"^(.+?)\.(?:srm|sav|rtc|dsv|dss|nv|nvram|fs|hi|eep|fla|mpk|sra|mcr|mcd|brm|"
    r"state(?:\d+|\.auto)?|auto\.state|\d+\.state)(?:\.(?:png|jpe?g|bak))?$"
)
_LIBRETRO = re.compile(r"^(.+?)\.\d+\.(?:state|png|jpe?g)$")
_PSP = ".config/ppsspp/PSP/"
_RA = "RetroArch/.retroarch/"
_NDS = "Emus/NDS/drastic/"


def _link(info: os.stat_result) -> bool:
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


def _folder(root: Path, rel: str) -> bool:
    """Check every component, including intermediate junctions on Windows."""
    for name in rel.split("/"):
        root = root / name
        try:
            info = root.lstat()
        except FileNotFoundError:
            return False
        if _link(info) or not stat.S_ISDIR(info.st_mode):
            return False
    return True


def is_card(root: Path) -> bool:
    """Detect the stock card layout. The drive letter can change on reconnect."""
    try:
        return (not _link(root.lstat()) and _folder(root, "Roms") and _folder(root, "Emus")
                and (_folder(root, "RetroArch") or _folder(root, "Imgs")))
    except OSError:
        return False


def discover() -> list[Path]:
    if os.name == "nt":
        import ctypes
        kernel = ctypes.windll.kernel32
        drives = kernel.GetLogicalDrives()
        roots = [Path(f"{chr(65 + n)}:/") for n in range(26) if drives & (1 << n)]
        roots = [p for p in roots if kernel.GetDriveTypeW(str(p)) in (2, 3)]
    else:
        roots = []
        for parent in ("/media", "/run/media", "/Volumes"):
            roots.extend(Path(parent).glob("*"))
            if parent != "/Volumes":
                roots.extend(Path(parent).glob("*/*"))
    return [p for p in roots if is_card(p)]


def _dirs(root: Path, parent: str) -> list[str]:
    if not _folder(root, parent):
        return []
    with os.scandir(root / parent) as entries:
        return sorted(e.name for e in entries if not e.name.startswith(".")
                      and e.is_dir(follow_symlinks=False) and not _link(e.stat(follow_symlinks=False)))


def _config(directory: Path) -> dict:
    file = directory / "config.json"
    try:
        info = file.lstat()
        if not _link(info) and stat.S_ISREG(info.st_mode) and info.st_size <= 128 * 1024:
            data = json.loads(file.read_text(encoding="utf-8-sig"))
            if isinstance(data, dict):
                return data
    except (FileNotFoundError, ValueError, RecursionError):
        pass
    return {}


def _extensions(code: str, config: dict) -> tuple[str, ...]:
    choices = (ext.strip().lstrip(".") for ext in str(config.get("extlist", "")).casefold().split("|"))
    allowed = tuple(dict.fromkeys(x for x in choices if x in _KNOWN))
    return allowed or tuple(_FORMATS.get(code.upper(), "").split())


def _system_layouts(root: Path):
    # Never use a path supplied by the card directly. Configs can map an
    # emulator to a differently named platform or a shared artwork directory.
    configs = {}
    for name in _dirs(root, "Emus"):
        config = _config(root / "Emus" / name)
        match = re.fullmatch(r"(?:\.\./\.\./|/mnt/SDCARD/)Roms/([\w -]+)/?",
                             str(config.get("rompath", "")), re.I)
        configs[(match[1] if match else name).casefold()] = name, config
    for code in _dirs(root, "Roms"):
        folder, config = configs.get(code.casefold(), ("", {}))
        extensions = _extensions(code, config)
        if extensions:
            yield code, extensions, _art_dir(config, f"Imgs/{code}"), folder, config


def _layouts(root: Path):
    for code, extensions, art, _, _ in _system_layouts(root):
        yield code, f"Roms/{code}", extensions, art
    for name in _dirs(root, "Best"):
        config = _config(root / "Best" / name)
        path = str(config.get("rompath", "Roms")).removeprefix("./").rstrip("/")
        if re.fullmatch(r"roms[\w -]*", path, re.I):
            folder = f"Best/{name}/{path}"
            yield "BEST", folder, _extensions("BEST", config) or tuple(sorted(_KNOWN)), _art_dir(config, folder)


def _art_dir(config: dict, default: str) -> str:
    match = re.fullmatch(r"(?:\.\./\.\./|/mnt/SDCARD/)Imgs/([\w -]+)/?",
                         str(config.get("imgpath", "")), re.I)
    return f"Imgs/{match[1]}" if match else default


def systems(root: Path) -> dict[str, tuple[str, ...]]:
    return {code: extensions for code, extensions, *_ in _system_layouts(root)}


def install_target(root: Path, system: str):
    """Use one configuration snapshot for the file filter, artwork and launcher."""
    for code, extensions, art, folder, config in _system_layouts(root):
        if code == system:
            return extensions, art, folder, config
    raise ValueError(system)


def art_dir(root: Path, system: str) -> str:
    return install_target(root, system)[1]


def _files(root: Path, folder: str) -> dict[str, int]:
    """One directory pass, reusing file sizes returned by FindFirstFile."""
    files = {}
    if not _folder(root, folder):
        return files
    pending = [folder]
    while pending:
        current = pending.pop()
        with os.scandir(root / current) as entries:
            for entry in entries:
                if entry.name.startswith(".") and not entry.name.endswith("_libretro"):
                    continue
                info = entry.stat(follow_symlinks=False)
                if _link(info):
                    continue
                name = f"{current}/{entry.name}"
                if stat.S_ISDIR(info.st_mode):
                    pending.append(name)
                elif stat.S_ISREG(info.st_mode):
                    files[name] = info.st_size
    return files


def companions(path: Path) -> tuple[str, ...]:
    """Return the immediate references of a CUE, GDI, TOC or M3U relative to its directory."""
    with path.open("rb") as stream:
        data = stream.read(1024 * 1024 + 1)
    if len(data) > 1024 * 1024:
        raise ValueError(path.name)
    kind = path.suffix.casefold()[1:]
    lines = [line.strip() for line in data.decode("utf-8-sig").splitlines() if line.strip()]
    refs = []
    for i, line in enumerate(lines):
        if kind == "cue":
            if not re.match(r"FILE\b", line, re.I):
                continue
            match = re.fullmatch(r'FILE\s+("[^"]+"|[^"]+?)\s+\w+', line, re.I)
            if not match:
                raise ValueError(path.name)
            line = match[1]
        elif kind == "toc":
            if not re.match(r"(?:DATAFILE|AUDIOFILE|FILE)\b", line, re.I):
                continue
            match = re.match(r'\w+\s+"([^"]+)"(?:\s|$)', line)
            if not match:
                raise ValueError(path.name)
            line = match[1]
        elif kind == "gdi":
            if i == 0:
                if not line.isdigit() or int(line) != len(lines) - 1:
                    raise ValueError(path.name)
                continue
            match = re.fullmatch(r'(?:\d+\s+){4}("[^"]+"|[^"]+?)\s+\d+', line)
            if not match:
                raise ValueError(path.name)
            line = match[1]
        elif kind == "m3u":
            if line.startswith("#"):
                continue
        else:
            raise ValueError(path.name)
        name = line.strip('"').replace("\\", "/")
        ref = PurePosixPath(name)
        allowed = _DISCS if kind == "m3u" else _TRACKS
        if (ref.is_absolute() or any(part.startswith(".") for part in ref.parts)
                or ":" in name or "\0" in name
                or ref.suffix.casefold()[1:] not in allowed):
            raise ValueError(path.name)
        refs.append(ref.as_posix())
    if not refs:
        raise ValueError(path.name)
    return tuple(dict.fromkeys(refs))


def _groups(root: Path, files: dict[str, int], extensions: tuple[str, ...]):
    """Collapse a playlist and all referenced tracks into one library entry."""
    lookup = {f.casefold(): f for f in files}
    roms = {f for f in files if PurePosixPath(f).suffix[1:].casefold() in extensions
            and PurePosixPath(f).name.casefold() not in BIOS and "/." not in f}
    children, referenced = {}, set()
    # An unreadable descriptor may also refer to a standalone-looking track.
    # Leave that system's files in place until the ambiguity is resolved.
    complete = True
    pending = [r for r in roms if r.rsplit(".", 1)[-1].casefold() in DESCRIPTORS]
    while pending:
        rom = pending.pop()
        if rom in children:
            continue
        children[rom] = []
        try:
            for name in companions(root / rom):
                child = lookup[f"{rom.rsplit('/', 1)[0]}/{name}".casefold()]
                if child == rom or PurePosixPath(child).name.casefold() in BIOS:
                    raise ValueError(name)
                children[rom].append(child)
                referenced.add(child)
                if child.rsplit(".", 1)[-1].casefold() in DESCRIPTORS:
                    pending.append(child)
        except (OSError, ValueError, KeyError):
            complete = False
    # Preserve a visible entry even when every file participates in a cycle.
    seen = set()
    for rom in sorted(roms - referenced) + sorted(roms & referenced):
        if rom in seen:
            continue
        tracks = {}
        pending = [rom]
        while pending:
            track = pending.pop()
            if track in tracks:
                continue
            tracks[track] = None
            pending.extend(reversed(children.get(track, ())))
        seen.update(tracks)
        yield rom, tuple(tracks), complete and rom not in referenced


def _disc_id(path: Path) -> str | None:
    # PSP UMD ISO 9660 primary volume descriptor, application-use field.
    try:
        with path.open("rb") as stream:
            stream.seek(0x8000)
            descriptor = stream.read(2048)
    except OSError:
        return None
    if descriptor.startswith(b"\x01CD001"):
        match = re.match(rb"([A-Z]{4})-?(\d{5})\|", descriptor[883:])
        if match:
            return (match[1] + match[2]).decode("ascii").casefold()
    return None


def _save_key(path: str) -> str | None:
    p = PurePosixPath(path.casefold())
    if path.startswith(_PSP):
        item = p.parts[4]
        return item[:9] if re.match(r"[a-z]{4}\d{5}", item) else None
    if "nvram" in p.parts[:-2]:
        return p.parts[p.parts.index("nvram") + 1]
    if p.suffix == ".cfg" and p.stem != "default" and path.startswith(_RA):
        return p.stem
    match = _LIBRETRO.match(p.name) if p.parent.name.endswith("_libretro") else None
    match = match or _SAVE.match(p.name)
    if match:
        return match[1]
    return None


def _sidecars(track: PurePosixPath, folder: str, art: str, artwork: dict, names: dict):
    """Look for both mirrored subfolders and the flat Imgs layout of FBNeo."""
    base = str(track.with_suffix(""))
    for prefix in dict.fromkeys((art + base[len(folder):], f"{art}/{track.stem}", base)):
        for ext in IMAGES:
            name = (prefix + "." + ext).casefold()
            cover = artwork.get(name) or names.get(name)
            if cover:
                yield cover
    for suffix in ("ips", "bps", "ups", "sbi", "sub", "ccd", "mds"):
        extra = names.get(f"{base}.{suffix}".casefold())
        if extra:
            yield extra


def scan(root: Path) -> list[Game]:
    """Index games, artwork and per-game data. All returned paths are card-relative."""
    if not is_card(root):
        raise FileNotFoundError(str(root))
    sizes = {}
    saves = defaultdict(set)
    for folder in (_RA + "saves", _RA + "states", _NDS + "backup", _NDS + "savestates",
                   _PSP + "SAVEDATA", _PSP + "PPSSPP_STATE"):
        sizes.update(_files(root, folder))
    has_psp_saves = any(path.startswith(_PSP) for path in sizes)
    for path in sizes:
        key = _save_key(path)
        if key:
            saves[key].add(path)
            if path.startswith(_NDS) and (slot := re.fullmatch(r"(.+)_\d+", key)):
                saves[slot[1]].add(path)
    games = []
    shared = set()
    images = {}
    for system, folder, extensions, art in _layouts(root):
        files = _files(root, folder)
        sizes.update(files)
        names = {f.casefold(): f for f in files}
        local = defaultdict(set)
        for path in files:
            key = _save_key(path)
            if key:
                local[key].add(path)
        for rom, tracks, complete in _groups(root, files, extensions):
            if art != folder and art not in images:
                covers = _files(root, art)
                sizes.update(covers)
                images[art] = {f.casefold(): f for f in covers}
            artwork = images.get(art, names)
            sidecars, data = {}, set()
            for track in tracks:
                p = PurePosixPath(track)
                stem = p.stem.casefold()
                for key in (stem, p.name.casefold()):
                    data.update(local.get(key, ()))
                    data.update(s for s in saves.get(key, ()) if s.startswith(_RA)
                                or (system == "NDS" and s.startswith(_NDS)))
                for extra in _sidecars(p, folder, art, artwork, names):
                    sidecars[extra] = None
            if system == "PSP" and has_psp_saves:
                code = _disc_id(root / rom) if rom.lower().endswith(".iso") else None
                if code:
                    data.update(s for s in saves.get(code, ()) if s.startswith(_PSP))
                else:
                    complete = False
            if system == "SS":
                memory = _RA + "saves/yabasanshiro/backup.bin"
                if memory in sizes:
                    data.add(memory)
                    shared.add(memory)
            cover = next((f for f in sidecars if f.rsplit(".", 1)[-1].casefold() in IMAGES), None)
            payload = tuple(dict.fromkeys((*tracks, *sidecars, *sorted(data))))
            games.append(Game(PurePosixPath(rom).stem, system, rom, cover,
                              payload, tuple(sorted(data)), sum(sizes[f] for f in payload), complete))
    counts = Counter(f for g in games for f in g.files)
    shared.update(path for path, count in counts.items() if count > 1)
    result = [replace(g, shared=tuple(f for f in g.files if f in shared),
                      removable=g.removable and g.rom not in shared) for g in games]
    if not is_card(root):
        raise FileNotFoundError(str(root))
    return sorted(result, key=lambda g: (g.title.casefold(), g.system, g.rom))
