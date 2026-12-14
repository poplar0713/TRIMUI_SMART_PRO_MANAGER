"""Verified, per-game transfers. No writes to launcher databases or emulator configs."""
from __future__ import annotations

import errno
import hashlib
import json
import os
import re
import shutil
import uuid
from dataclasses import asdict, dataclass
from datetime import datetime
from functools import wraps
from pathlib import Path, PureWindowsPath
from tempfile import mkdtemp
from threading import Event
from typing import Callable

from .emulators import launcher_present
from .images import read_image
from .library import BIOS, DESCRIPTORS, IMAGES, Game, companions, install_target, is_card, scan
from .rom_formats import check_header
from .zip_check import check_zip

Progress = Callable[[int, int], None]
_SPACE_MARGIN = 1024 * 1024


class TransferError(Exception):
    def __init__(self, code: str, detail: str = ""):
        self.code, self.detail = code, str(detail)
        super().__init__(code, self.detail)


def _translate_io(func):
    @wraps(func)
    def wrapped(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except OSError as exc:
            code = {errno.ENOSPC: "space", errno.EFBIG: "format",
                    errno.EEXIST: "conflict"}.get(exc.errno, "io")
            raise TransferError(code, str(exc)) from exc
    return wrapped


@dataclass(frozen=True)
class Backup:
    folder: Path
    game: Game
    created: str
    recovery: bool = False

    @property
    def root(self) -> Path:
        return self.folder / "files"


def _absolute(path: Path) -> Path:
    path = Path(os.path.abspath(path))
    for node in (path, *path.parents):
        if node.is_symlink() or getattr(node, "is_junction", lambda: False)():
            raise TransferError("unsafe", str(node))
    return path


def _parts(rel: str) -> list[str]:
    # Treat manifests and playlist filenames as untrusted, including on POSIX.
    if not isinstance(rel, str) or re.search(r'[\x00-\x1f<>:"\\|?*]', rel):
        raise TransferError("unsafe", str(rel))
    parts = rel.split("/")
    for part in parts:
        if (not part or part.endswith((" ", ".")) or
                PureWindowsPath(part).is_reserved()):
            raise TransferError("unsafe", rel)
    return parts


def _path(root: Path, rel: str) -> Path:
    return _absolute(root.joinpath(*_parts(rel)))


def _validate(game: Game) -> None:
    names = set(game.files)
    if (game.rom not in names or not names.issuperset(game.saves + game.shared)
            or game.rom in game.saves
            or (game.cover is not None and (
                game.cover not in names or _extension(Path(game.cover)) not in IMAGES))
            or len({p.casefold() for p in names}) != len(game.files)):
        raise TransferError("unsafe", game.rom)
    rom = _parts(game.rom.casefold())
    standard = len(rom) >= 3 and rom[:2] == ["roms", game.system.casefold()]
    collection = (game.system == "BEST" and len(rom) >= 4
                  and rom[0] == "best" and rom[2].startswith("roms"))
    if not (standard or collection):
        raise TransferError("unsafe", game.rom)
    for rel in game.files:
        parts = _parts(rel.casefold())
        if (len(parts) >= 3 and parts[:2] == rom[:2] and
                (standard or parts[2].startswith(("roms", "imgs")))):
            continue
        if len(parts) >= 3 and parts[0] == "imgs" and _extension(Path(rel)) in IMAGES:
            continue
        if rel in game.saves and (
            (len(parts) >= 4 and parts[:2] == ["retroarch", ".retroarch"]
             and parts[2] in {"saves", "states"})
            or (len(parts) >= 5 and parts[:3] == ["emus", "nds", "drastic"]
                and parts[3] in {"backup", "savestates"})
            or (len(parts) >= 5 and parts[:3] == [".config", "ppsspp", "psp"]
                and parts[3] in {"savedata", "ppsspp_state"})
        ):
            continue
        raise TransferError("unsafe", rel)


def card_token(root: Path) -> tuple:
    """Identify the mounted volume, including a card change at the same letter."""
    try:
        root = _absolute(root)
        if is_card(root):
            stats = (root.stat(), _path(root, "Roms").stat())
            return tuple((s.st_dev, s.st_ino, getattr(s, "st_birthtime_ns", 0))
                         for s in stats)
    except OSError:
        pass
    raise TransferError("card", str(root))


def _check(root: Path, token: tuple) -> None:
    if token != card_token(root):
        raise TransferError("card", str(root))


def _separate(root: Path, vault: Path) -> None:
    if vault.is_relative_to(root) or root.is_relative_to(vault):
        raise TransferError("unsafe", str(vault))


def _current(root: Path, rom: str) -> Game:
    for game in scan(root):
        if game.rom == rom:
            return game
    raise TransferError("changed", rom)


def _fat32(path: Path) -> bool:
    if os.name != "nt":
        # macOS reports FAT12/16/32 volumes as msdos and Linux as vfat.
        from PySide6.QtCore import QStorageInfo
        volume = QStorageInfo(str(path))
        return volume.isValid() and volume.fileSystemType().data().lower() in {b"msdos", b"vfat"}
    import ctypes
    fs = ctypes.create_unicode_buffer(64)
    ok = ctypes.windll.kernel32.GetVolumeInformationW(
        path.anchor, None, 0, None, None, None, fs, len(fs))
    return bool(ok) and fs.value.upper() in {"FAT", "FAT32"}


def _space(path: Path, sizes: dict[str, int]) -> None:
    largest = max(sizes, key=sizes.get)
    if sizes[largest] >= 2**32 and _fat32(path):
        raise TransferError("format", f"FAT32 · < 4 GiB · {largest}")
    if shutil.disk_usage(path).free < sum(sizes.values()) + _SPACE_MARGIN:
        raise TransferError("space", str(path))


def _digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _signature(path: Path) -> tuple:
    info = path.stat()
    return info.st_size, info.st_mtime_ns, info.st_dev, info.st_ino


def _copy(sources: dict[str, Path], dest: Path, progress: Progress | None,
          root: Path, token: tuple, expected: dict[str, str] | None = None) -> dict[str, str]:
    """Write only to a private staging directory. Read each file back from disk."""
    initial = {name: _signature(src) for name, src in sources.items()}
    sizes = {name: meta[0] for name, meta in initial.items()}
    total = sum(sizes.values())
    _space(dest, sizes)
    done = 0
    hashes = {}
    for name, src in sources.items():
        _check(root, token)
        out = _path(dest, name)
        out.parent.mkdir(parents=True, exist_ok=True)
        h = hashlib.sha256()
        with src.open("rb") as reader, out.open("xb") as writer:
            while chunk := reader.read(1024 * 1024):
                h.update(chunk)
                writer.write(chunk)
                done += len(chunk)
                if progress:
                    progress(done, total)
            writer.flush()
            os.fsync(writer.fileno())
        if initial[name] != _signature(src):
            raise TransferError("changed", name)
        if ((expected is not None and h.hexdigest() != expected[name]) or
                _digest(out) != h.hexdigest()):
            raise TransferError("corrupt", name)
        hashes[name] = h.hexdigest()
        # Preserve the timestamp used to order save slots.
        os.utime(out, ns=(out.stat().st_atime_ns, initial[name][1]))
    return hashes


def _read(folder: Path) -> tuple[Backup, dict[str, str]]:
    """Revalidate metadata at use time, never trusting paths cached by the UI."""
    try:
        folder = _absolute(folder)
        manifest = _path(folder, "manifest.json")
        if manifest.stat().st_size > 8 * 1024 * 1024:
            raise ValueError
        data = json.loads(manifest.read_text("utf-8"))
        if (data["version"] != 1 or not isinstance(data["created"], str)
                or not isinstance(data["sha256"], dict)):
            raise ValueError
        fields = data["game"]
        for key in ("files", "saves", "shared"):
            if not isinstance(fields[key], list) or not all(isinstance(n, str) for n in fields[key]):
                raise ValueError
            fields[key] = tuple(fields[key])
        game = Game(**fields)
        if (type(game.size) is not int or game.size < 0
                or not all(isinstance(v, str) and v for v in (game.title, game.system, game.rom))
                or (game.cover is not None and not isinstance(game.cover, str))
                or not isinstance(game.removable, bool)):
            raise ValueError
        _validate(game)
        datetime.fromisoformat(data["created"])
        item = Backup(folder, game, data["created"], data.get("recovery") is True)
        hashes = data["sha256"]
        if (set(hashes) != set(game.files)
                or any(not re.fullmatch("[0-9a-f]{64}", h) for h in hashes.values())):
            raise ValueError
        if game.cover:
            _path(item.root, game.cover)
        return item, hashes
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RecursionError) as exc:
        raise TransferError("corrupt", str(folder)) from exc


@_translate_io
def backups(vault: Path) -> list[Backup]:
    vault = _absolute(vault)
    found = []
    if vault.is_dir():
        for folder in vault.iterdir():
            if folder.name.startswith(".") or not (folder / "manifest.json").is_file():
                continue
            try:
                found.append(_read(folder)[0])
            except TransferError:
                continue
    return sorted(found, key=lambda item: (item.created, item.folder.name), reverse=True)


def _publish(src: Path, target: Path) -> None:
    """Create the final name without overwriting a file created concurrently."""
    target.parent.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":
        src.rename(target)  # Windows rename fails on an existing destination.
    else:
        os.link(src, target)
        src.unlink()


def _commit(root: Path, token: tuple, stage: Path,
            incoming: dict[str, str], outgoing: dict[str, str]) -> None:
    # Originals have already been backed up. Keep them until every rename works.
    moved = []
    try:
        for name, digest in outgoing.items():
            _check(root, token)
            src = _path(root, name)
            parked = _path(stage / "old", name)
            _publish(src, parked)
            moved.append((parked, src))
            if _digest(parked) != digest:
                raise TransferError("changed", name)
        for name in incoming:
            _check(root, token)
            src = _path(stage / "new", name)
            dest = _path(root, name)
            _publish(src, dest)
            moved.append((dest, src))
        _check(root, token)
    except Exception:
        try:
            for src, dest in reversed(moved):
                _check(root, token)
                _publish(src, dest)
        except (OSError, TransferError) as exc:
            # Leave the staging directory intact if even rollback is interrupted.
            raise TransferError("partial", str(stage)) from exc
        raise


def _transaction(root: Path, token: tuple, sources: dict[str, Path],
                 outgoing: dict[str, str], progress: Progress | None,
                 expected: dict[str, str] | None = None) -> None:
    _check(root, token)
    stage = Path(mkdtemp(prefix=".trimui-", dir=root))
    try:
        (stage / "new").mkdir()
        incoming = _copy(sources, stage / "new", progress, root, token, expected) if sources else {}
        _commit(root, token, stage, incoming, outgoing)
    except Exception as exc:
        if not isinstance(exc, TransferError) or exc.code != "partial":
            _check(root, token)
            shutil.rmtree(stage, ignore_errors=True)
        raise
    try:
        _check(root, token)
        shutil.rmtree(stage)
    except (OSError, TransferError) as exc:
        raise TransferError("partial", str(stage)) from exc


@_translate_io
def backup(root: Path, vault: Path, game: Game, remove: bool = False,
           progress: Progress | None = None, *, reuse: Backup | None = None,
           expected_token=None, recovery=False, batch_index=None) -> Backup:
    root, vault = _absolute(root), _absolute(vault)
    token = card_token(root)
    if expected_token is not None and token != expected_token:
        raise TransferError("card", root)
    _separate(root, vault)
    _validate(game)
    if remove and (not game.removable or game.rom in game.shared):
        raise TransferError("shared", game.rom)
    vault.mkdir(parents=True, exist_ok=True)
    now = datetime.now().astimezone()
    folder = vault / (now.strftime("%Y%m%d-%H%M%S-%f-") + uuid.uuid4().hex[:10])
    sources = {name: _path(root, name) for name in game.files}
    if batch_index is not None:
        # Only a non-removing sync may share its recent card snapshot. A
        # removal or save overwrite must always re-enumerate the entire card.
        if remove or recovery or batch_index.get(game.rom) != game:
            raise TransferError("changed", game.rom)
        signatures = {name: _signature(src) for name, src in sources.items()}
    tmp = Path(mkdtemp(prefix=".incoming-", dir=vault))
    try:
        (tmp / "files").mkdir()
        # A sync snapshot is standalone, even if an older version is removed.
        # Reuse verified local bytes instead of retransferring unchanged files.
        original = None
        if reuse is not None:
            if remove or reuse.folder.parent != vault or reuse.game.rom != game.rom:
                raise TransferError("unsafe", game.rom)
            prior, known = _read(reuse.folder)
            if prior != reuse:
                raise TransferError("changed", game.rom)
            original = {name: _digest(src) for name, src in sources.items()}
            for name, digest in original.items():
                if known.get(name) == digest:
                    local = _path(reuse.root, name)
                    if local.is_file() and _digest(local) == digest:
                        sources[name] = local
        hashes = _copy(sources, tmp / "files", progress, root, token, original)
        _check(root, token)
        # The displayed file list may be stale even on the same card (new save slot).
        if ((batch_index is None and _current(root, game.rom) != game) or
                (batch_index is not None and any(_signature(_path(root, n)) != sig
                                                  for n, sig in signatures.items()))):
            raise TransferError("changed", game.rom)
        created = now.isoformat(timespec="seconds")
        data = dict(version=1, created=created, game=asdict(game), sha256=hashes)
        if recovery:
            data["recovery"] = True
        with (tmp / "manifest.json").open("x", encoding="utf-8") as out:
            json.dump(data, out, ensure_ascii=False, indent=2)
            out.flush()
            os.fsync(out.fileno())
        if _read(tmp) != (Backup(tmp, game, created, recovery), hashes):
            raise TransferError("corrupt", str(tmp))
        tmp.rename(folder)
    except Exception:
        shutil.rmtree(tmp, ignore_errors=True)
        raise
    if remove:
        outgoing = {n: h for n, h in hashes.items() if n not in game.shared}
        _transaction(root, token, {}, outgoing, None)
    return Backup(folder, game, created, recovery)


def _receive(root: Path, token: tuple, sources: dict[str, Path],
             expected: dict[str, str] | None, progress: Progress | None,
             game: Game | None = None, vault: Path | None = None,
             overwrite_saves: bool = False, keep_shared_saves: bool = False) -> None:
    """Skip byte-identical files. Only backed-up, unshared saves may be replaced."""
    incoming, replace = {}, set()
    for name, src in sources.items():
        target = _path(root, name)
        if target.exists():
            if not target.is_file():
                raise TransferError("conflict", name)
            digest = _digest(src)
            if expected is not None and digest != expected[name]:
                raise TransferError("corrupt", name)
            if _digest(target) == digest:
                continue
            if keep_shared_saves and game and name in game.shared and name in game.saves:
                # A shared memory card may have advanced since archiving another game.
                continue
            if not (game and overwrite_saves and name in game.saves and vault):
                raise TransferError("conflict", name)
            if name in game.shared:
                raise TransferError("shared", name)
            replace.add(name)
        incoming[name] = src
    if not incoming:
        _check(root, token)
        return
    outgoing = {}
    report = progress
    if replace:
        _check(root, token)
        current = _current(root, game.rom)
        if not replace.issubset(set(current.saves) - set(current.shared)):
            raise TransferError("shared", game.rom)
        upcoming = sum(src.stat().st_size for src in incoming.values())
        first = None
        if progress:
            def first(done, total):
                progress(done, total + upcoming)

            def report(done, total):
                progress(current.size + done, current.size + total)

        previous = backup(root, vault, current, progress=first, expected_token=token, recovery=True)
        if _current(root, game.rom) != current:
            raise TransferError("changed", game.rom)
        _, original = _read(previous.folder)
        outgoing = {name: original[name] for name in replace}
    _transaction(root, token, incoming, outgoing, report, expected)


@_translate_io
def restore(root: Path, item: Backup, saves_only: bool = False,
            progress: Progress | None = None, overwrite_saves: bool = False,
            keep_shared_saves: bool = False, *, expected_token=None) -> None:
    root = _absolute(root)
    token = card_token(root)
    if expected_token is not None and token != expected_token:
        raise TransferError("card", root)
    _separate(root, _absolute(item.folder).parent)
    saved, hashes = _read(item.folder)
    if saved != item:
        raise TransferError("changed", str(item.folder))
    game = saved.game
    if saves_only:
        if not game.saves:
            raise TransferError("format", game.rom)
        rom = _path(root, game.rom)
        if not rom.is_file() or _digest(rom) != hashes[game.rom]:
            raise TransferError("conflict", game.rom)
    names = game.saves if saves_only else game.files
    sources = {name: _path(saved.root, name) for name in names}
    if not all(src.is_file() for src in sources.values()):
        raise TransferError("corrupt", str(saved.folder))
    _receive(root, token, sources, hashes, progress, game,
             saved.folder.parent, overwrite_saves, keep_shared_saves and not saves_only)


def _extension(path: Path) -> str:
    return path.suffix.lstrip(".").casefold()


def save_destination(game: Game, source: Path) -> str | None:
    """Only infer paths for ordinary RetroArch saves, never native emulator slots."""
    if game.system.upper() in {"PSP", "NDS"}:
        return None
    ext = _extension(source)
    if ext in ("srm", "sav"):
        kind = "saves"
    elif re.fullmatch(r"state[0-9]*", ext):
        kind = "states"
    else:
        return None
    return f"RetroArch/.retroarch/{kind}/{Path(game.rom).stem}.{ext}"


class InstallError(TransferError):
    """A specific, translatable explanation for a blocked installation."""
    def __init__(self, reason, detail="", code="format", *, need=0, free=0):
        super().__init__(code, detail)
        self.reason, self.need, self.free = reason, need, free
        self.protected = set()


@dataclass(frozen=True)
class Review:
    reason: str
    size: int
    token: tuple
    files: tuple

    @property
    def passed(self):
        return self.reason in ("header", "zip_ok")


def _install_files(rom, system, cancel):
    """Resolve local tracks once, distinguishing shared tracks from a reference loop."""
    sources, signatures, visiting = {}, {}, set()

    def visit(src):
        if cancel.is_set():
            raise TransferError("changed")
        rel = src.relative_to(rom.parent).as_posix()
        name = f"Roms/{system}/{rel}"
        if src in visiting or len(visiting) >= 32:
            raise InstallError("cycle", rel)
        if name in sources:
            return
        if not src.is_file():
            if src != rom:
                raise InstallError("missing", rel)
            raise TransferError("io", rel)
        if src.name.casefold() in BIOS or src.name.startswith(".") or len(sources) >= 2048:
            raise TransferError("format", rel)
        signatures[name] = _signature(src)
        if not signatures[name][0]:
            raise InstallError("empty", rel)
        sources[name] = src
        if _extension(src) in DESCRIPTORS:
            try:
                refs = companions(src)
            except ValueError as exc:
                raise InstallError("cycle", rel) from exc
            visiting.add(src)
            for child in refs:
                visit(_path(src.parent, child))
            visiting.remove(src)

    visit(rom)
    return sources, signatures


def _same_file(src, dest, cancel):
    if not dest.is_file() or src.stat().st_size != dest.stat().st_size:
        return False
    with src.open("rb") as left, dest.open("rb") as right:
        while not cancel.is_set():
            data = left.read(1024 * 1024)
            if data != right.read(1024 * 1024):
                return False
            if not data:
                return True
    raise TransferError("changed")


def _plan_install(root, token, system, rom, cover, cancel, *, check_space=True, layout=None):
    _check(root, token)
    rom = _absolute(rom)
    ext = _extension(rom)
    try:
        allowed, art, folder, config = layout or install_target(root, system)
    except ValueError as exc:
        raise TransferError("changed", system) from exc
    if len(_parts(system)) != 1 or ext not in allowed:
        raise InstallError("extension", rom.name)
    sources, signatures = _install_files(rom, system, cancel)
    if cover is not None:
        cover = _absolute(cover)
        if _extension(cover) not in IMAGES or not cover.is_file():
            raise InstallError("cover", cover.name)
        name = f"{art}/{rom.stem}.{_extension(cover)}"
        signatures[name] = _signature(cover)
        if read_image(cover) is None:
            raise InstallError("cover", cover.name)
        sources[name] = cover

    incoming = {}
    for name, src in sources.items():
        if cancel.is_set():
            raise TransferError("changed")
        target = _path(root, name)
        if target.exists():
            if not _same_file(src, target, cancel):
                raise TransferError("conflict", name)
        else:
            incoming[name] = signatures[name][0]
    if not incoming:
        raise InstallError("duplicate", rom.name, "conflict")
    if max(incoming.values()) >= 2**32 and _fat32(root):
        raise InstallError("fat", max(incoming, key=incoming.get))
    size = sum(incoming.values())
    need = size + _SPACE_MARGIN
    free = shutil.disk_usage(root).free
    if ext == "zip":
        reason = check_zip(rom, system, allowed, cancel)
    elif ext in DESCRIPTORS:
        reason = "links"
    else:
        with rom.open("rb") as stream:
            head = stream.read(65536)
        reason = check_header(ext, head, rom.stat().st_size)
        # An ordinary ISO 9660 volume can contain arbitrary PC data.
        if (ext == "iso" and reason == "header" and system.upper() == "PSP"
                and not head[0x8008:0x8028].startswith(b"PSP GAME")):
            reason = "unknown"
    if cancel.is_set() or reason == "cancelled":
        raise TransferError("changed")
    if reason not in {"header", "zip_ok", "unknown", "suspect", "zip_basic", "zip_limit", "links"}:
        raise InstallError(reason, rom.name)
    if reason in ("header", "zip_ok") and not launcher_present(root, folder, config):
        reason = "engine"
    if any(_signature(src) != signatures[name] for name, src in sources.items()):
        raise TransferError("changed", rom.name)
    _check(root, token)
    if check_space and free < need:
        # Only offer cleanup after validating the incoming game. Protect any
        # tracks already present and inputs selected directly from the card.
        error = InstallError("space", code="space", need=need, free=free)
        error.protected = {name.casefold() for name in sources}
        error.protected.update(src.relative_to(root).as_posix().casefold()
                               for src in sources.values() if src.is_relative_to(root))
        raise error
    snapshot = tuple((name, src, signatures[name]) for name, src in sources.items())
    return Review(reason, size, token, snapshot), sources


@_translate_io
def check_install(root: Path, token: tuple, system: str, rom: Path, cover: Path | None,
                  cancel: Event) -> Review:
    """Run read-only checks without creating even a staging directory on the card."""
    review, _ = _plan_install(_absolute(root), token, system, rom, cover, cancel)
    return review


@_translate_io
def install(root: Path, system: str, rom: Path, cover: Path | None = None,
            progress: Progress | None = None, *, reviewed: Review | None = None) -> None:
    """Recheck the selected inputs and card before allowing any write."""
    root = _absolute(root)
    token = reviewed.token if reviewed else card_token(root)
    review, sources = _plan_install(root, token, system, rom, cover, Event())
    if reviewed and review != reviewed:
        raise TransferError("changed", rom.name)
    _receive(root, token, sources, None, progress)


@_translate_io
def import_save(root: Path, vault: Path, game: Game, source: Path,
                target: str | None = None, progress: Progress | None = None,
                overwrite_saves: bool = False) -> None:
    """Import a save into a known slot, or infer a standard RetroArch slot."""
    root, vault, source = _absolute(root), _absolute(vault), _absolute(source)
    token = card_token(root)
    _separate(root, vault)
    _validate(game)
    if not source.is_file() or not source.stat().st_size:
        raise TransferError("format", source.name)
    if _current(root, game.rom) != game:
        raise TransferError("changed", game.rom)
    ext = _extension(source)
    if target is None:
        target = save_destination(game, source)
        if target is None:
            raise TransferError("format", source.name)
    elif target not in game.saves:
        raise TransferError("unsafe", target)
    elif ext != _extension(Path(target)) and {ext, _extension(Path(target))} != {"srm", "sav"}:
        raise TransferError("format", source.name)
    if target in game.shared:
        raise TransferError("shared", target)
    _receive(root, token, {target: source}, None, progress, game, vault, overwrite_saves)
