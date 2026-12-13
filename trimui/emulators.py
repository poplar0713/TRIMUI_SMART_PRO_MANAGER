"""Read launcher metadata without running code or following links on the card."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path, PureWindowsPath
import re
import shlex
import stat

from .library import _config, _dirs, _link


@dataclass(frozen=True)
class Emulator:
    code: str
    folder: str = ""
    label: str = ""
    engine: str = ""
    alternatives: tuple[str, ...] = ()
    extensions: tuple[str, ...] = ()


_CORE_NAMES = {
    "fbalpha2012": "FB Alpha 2012", "fbalpha2012_cps1": "FB Alpha 2012 CPS1",
    "fbalpha2012_cps2": "FB Alpha 2012 CPS2", "fbneo": "FBNeo", "flycast": "Flycast",
    "genesis_plus_gx": "Genesis Plus GX", "mamearcade": "MAME",
    "mame2003_plus": "MAME 2003-Plus", "mednafen_ngp": "Mednafen NGP",
    "mednafen_supergrafx": "Mednafen SuperGrafx", "mednafen_wswan": "Mednafen WonderSwan",
    "mgba": "mGBA", "pcsx_rearmed": "PCSX ReARMed", "picodrive": "PicoDrive",
    "prosystem": "ProSystem", "stella": "Stella", "yabasanshiro": "YabaSanshiro",
}
_STANDALONE = {"drastic": "DraStic", "ppssppsdl": "PPSSPP"}
_MAX_SCRIPT = 64 * 1024


def _script_name(value) -> str:
    if isinstance(value, str):
        name = value.removeprefix("./")
        if (re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]{0,120}\.sh", name)
                and not PureWindowsPath(name).is_reserved()):
            return name
    return ""


def launcher_present(root: Path, folder: str, config: dict) -> bool:
    """Check the declared default script without running it or following links."""
    name = _script_name(config.get("launch"))
    if not folder or not name:
        return False
    try:
        info = (root / "Emus" / folder / name).lstat()
        return not _link(info) and stat.S_ISREG(info.st_mode) and info.st_size > 0
    except OSError:
        return False


def _script_engine(script: Path) -> str:
    """Recognize a single unambiguous core in simple stock launch commands."""
    try:
        info = script.lstat()
        if _link(info) or not stat.S_ISREG(info.st_mode) or info.st_size > _MAX_SCRIPT:
            return ""
        with script.open("rb") as f:
            content = f.read(_MAX_SCRIPT + 1)
        if len(content) > _MAX_SCRIPT:
            return ""
        text = content.decode("utf-8-sig")
    except (OSError, UnicodeError):
        return ""
    engines = set()
    for line in text.splitlines():
        try:
            words = iter(shlex.split(line, comments=True))
        except ValueError:
            continue
        cmd = next((w for w in words if w != "exec" and not re.match(r"^\w+=", w)), "")
        program = cmd.rsplit("/", 1)[-1].casefold()
        if program in _STANDALONE:
            engines.add(_STANDALONE[program])
        elif program in {"retroarch", "retroarch64", "ra64.trimui", "ra32.trimui"}:
            for arg in words:
                if arg not in {"-L", "--libretro"}:
                    continue
                filename = next(words, "").rsplit("/", 1)[-1]
                match = re.fullmatch(r"([A-Za-z0-9_-]{1,64})_libretro\.so", filename)
                if not match:
                    return ""
                engines.add(_CORE_NAMES.get(match[1].casefold(), match[1]))
    return engines.pop() if len(engines) == 1 else ""


def _label(value) -> str:
    return value.strip() if isinstance(value, str) and len(value) <= 96 and value.isprintable() else ""


def _choices(config: dict, directory: Path) -> tuple[str, tuple[str, ...]]:
    default = _script_name(config.get("launch"))
    options = config.get("launchlist")
    names = {}
    if isinstance(options, list):
        for row in options:
            if isinstance(row, dict):
                script, name = _script_name(row.get("launch")), _label(row.get("name"))
                if script and name:
                    names.setdefault(script, name)
    engine = names.pop(default, "")
    if not engine and default:
        engine = _script_engine(directory / default)
    return engine, tuple(dict.fromkeys(name for name in names.values() if name != engine))


def read_emulators(root: Path, platforms: dict[str, tuple[str, ...]]) -> dict[str, Emulator]:
    """Key metadata by the ROM system, which can differ from the Emus folder."""
    result = {code: Emulator(code, extensions=exts) for code, exts in platforms.items()}
    codes = {code.casefold(): code for code in platforms if code.upper() != "BEST"}
    try:
        if _link(root.lstat()):
            return result
        folders = _dirs(root, "Emus")
    except OSError:
        return result
    for folder in folders:
        directory = root / "Emus" / folder
        try:
            config = _config(directory)
        except OSError:
            continue
        # Mirror library._layouts: use rompath for matching only, never as an input path.
        match = re.fullmatch(r"(?:\.\./\.\./|/mnt/SDCARD/)Roms/([\w -]+)/?",
                             str(config.get("rompath", "")), re.I)
        code = codes.get((match[1] if match else folder).casefold())
        if code and config:
            engine, alternatives = _choices(config, directory)
            result[code] = Emulator(code, folder, _label(config.get("label")),
                                    engine, alternatives, platforms[code])
    return result
