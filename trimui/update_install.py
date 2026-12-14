"""Stage and restart a Windows one-file build without a shell or elevated helper."""
from dataclasses import dataclass
import hashlib
import os
from pathlib import Path
import re
import secrets
import stat
import subprocess
import sys
from threading import Event
import time

from . import __version__, releases
from .releases import Release, ReleaseError


_RESTART = "TRIMUI_MANAGER_UPDATE"
_PREFIX = ".trimui-update-"


def packaged() -> bool:
    return sys.platform == "win32" and bool(getattr(sys, "frozen", False))


def mac_app() -> bool:
    """The macOS app checks for releases, but is replaced from a new disk image."""
    return sys.platform == "darwin" and bool(getattr(sys, "frozen", False))


def _regular(path: Path, directory=False):
    info = path.lstat()
    kind = stat.S_ISDIR if directory else stat.S_ISREG
    return kind(info.st_mode) and not (
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


def _digest(path: Path) -> str:
    if not _regular(path):
        raise ReleaseError("invalid")
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


@dataclass(frozen=True)
class Package:
    target: Path
    token: str
    release: Release
    original_hash: str

    @property
    def folder(self):
        return self.target.parent / (_PREFIX + self.token)

    @property
    def candidate(self):
        return self.folder / releases.ASSET_NAME

    @property
    def previous(self):
        return self.folder / "previous.exe"

    def discard(self):
        # Never discard the only surviving copy of the original executable.
        try:
            if _regular(self.folder, directory=True) and not self.previous.exists():
                self.candidate.unlink(missing_ok=True)
                self.folder.rmdir()
        except OSError:
            pass


def prepare(release: Release, cancel: Event, report) -> Package:
    if not packaged():
        raise ReleaseError("source")
    if not release.newer_than(__version__):
        raise ReleaseError("invalid")
    target = Path(sys.executable)
    # Never put an update on the handheld or a network share.
    from ctypes import windll
    if (target.suffix.casefold() != ".exe" or windll.kernel32.GetDriveTypeW(target.anchor) != 3
            or ((Path(target.anchor) / "Roms").is_dir() and (Path(target.anchor) / "Emus").is_dir())):
        raise ReleaseError("disk")
    try:
        pkg = Package(target, secrets.token_hex(16), release, _digest(target))
        pkg.folder.mkdir(mode=0o700)
        try:
            releases.download(release, pkg.candidate, report, cancel)
        except Exception:
            pkg.discard()
            raise
        return pkg
    except OSError as exc:
        raise ReleaseError("disk") from exc


def _launch(pkg):
    # A new one-file bootloader must unpack independently of the exiting app.
    session = f"{pkg.token}:{pkg.release.tag}:{pkg.original_hash}"
    env = {**os.environ, "PYINSTALLER_RESET_ENVIRONMENT": "1", _RESTART: session}
    return subprocess.Popen([str(pkg.target)], cwd=pkg.target.parent, env=env)


def _wait_for_app(pkg, process):
    deadline = time.monotonic() + 90
    while time.monotonic() < deadline:
        if process.poll() is not None:
            break
        if (pkg.folder / "started").is_file():
            return
        time.sleep(0.15)
    raise ReleaseError("failed")


def install(pkg: Package):
    """Run only after confirmation. Both renames stay on the original volume."""
    try:
        if (not pkg.release.newer_than(__version__) or not _regular(pkg.folder, directory=True)
                or pkg.candidate.stat().st_size != pkg.release.size
                or _digest(pkg.candidate) != pkg.release.sha256
                or _digest(pkg.target) != pkg.original_hash
                or (pkg.folder / "started").exists() or pkg.previous.exists()):
            raise ReleaseError("invalid")
        # Windows rename refuses an existing destination. Never overwrite
        # an unrelated file if a second instance races this one.
        pkg.target.rename(pkg.previous)
        moved = False
        try:
            pkg.candidate.rename(pkg.target)
            moved = True
            if _digest(pkg.target) != pkg.release.sha256:
                raise ReleaseError("invalid")
            _wait_for_app(pkg, _launch(pkg))
        except Exception:
            if moved and pkg.target.exists() and _digest(pkg.target) == pkg.release.sha256:
                pkg.target.rename(pkg.candidate)
            if not pkg.target.exists():
                pkg.previous.rename(pkg.target)
            raise
    except OSError as exc:
        raise ReleaseError("disk") from exc
    finally:
        pkg.discard()


@dataclass(frozen=True)
class Restart:
    folder: Path
    previous_hash: str

    def acknowledge(self):
        # Called by the new instance only after its window can be displayed.
        if not _regular(self.folder, directory=True):
            raise ReleaseError("invalid")
        if _digest(self.folder / "previous.exe") != self.previous_hash:
            raise ReleaseError("invalid")
        (self.folder / "started").touch(exist_ok=False)

    def clean(self):
        """Remove only our own unchanged backup after Windows releases its lock."""
        for _ in range(45):
            time.sleep(1)
            try:
                if not _regular(self.folder, directory=True):
                    return
                old = self.folder / "previous.exe"
                if _digest(old) != self.previous_hash:
                    return
                old.unlink()
                (self.folder / "started").unlink(missing_ok=True)
                self.folder.rmdir()
                return
            except PermissionError:
                continue
            except (OSError, ReleaseError):
                return


def startup_session() -> Restart | None:
    raw = os.environ.pop(_RESTART, "")
    if not raw or not packaged():
        return None
    match = re.fullmatch(r"([0-9a-f]{32}):v([0-9.]+):([0-9a-f]{64})", raw)
    if not match or match[2] != __version__:
        raise ReleaseError("invalid")
    folder = Path(sys.executable).parent / (_PREFIX + match[1])
    return Restart(folder, match[3])
