"""Read-only firmware profile checks. A matching file never guarantees emulation."""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
from pathlib import Path
import re
import stat

from . import emulators, library, transfer
from .identify import payload_extension
from .inspect_text import tr


@dataclass(frozen=True)
class Check:
    system: str
    engine: str
    path: str
    expected: str
    actual: str
    status: str
    required: bool = False
    scope: str = ""


# Facts from Libretro Docs, https://docs.libretro.com/library/<core>/ BIOS tables.
# Keys combine the actual default core and the system. Do not warn e.g. MD
# cartridge users about Sega CD firmware or DraStic users about melonDS.
_GB = ("gb_bios.bin", "32fbbd84168d3482956eb3c5051637f5")
_GBC = ("gbc_bios.bin", "dbfce9db9deaa2567f6a84fde55f9680")
_PCE = ("syscard3.pce", "38179df8f4ac870017db21ebcbf53114", True, "CD-ROM²")
_PROFILES = {
    # mgba, gambatte, sameboy, fceumm
    ("mgba", "GBA"): [("gba_bios.bin", "a860e8c0b6d573d191e4ec7db1b1e4f6")],
    ("mgba", "GB"): [_GB], ("mgba", "GBC"): [_GBC],
    ("gambatte", "GB"): [_GB], ("gambatte", "GBC"): [_GBC],
    ("sameboy", "GB"): [("dmg_boot.bin", _GB[1])],
    ("sameboy", "GBC"): [("cgb_boot.bin", _GBC[1])],
    ("fceumm", "FC"): [("disksys.rom", "ca30b50f880eb660a320674ed365ef7a", True, "FDS")],
    # melonds, flycast, yabasanshiro, prosystem, beetle_lynx
    ("melonds", "NDS"): [("bios7.bin", "df692a80a5b1bc90728bc3dfc76cd948"),
                         ("bios9.bin", "a392174eb3e572fed6447e956bde4b25")],
    ("flycast", "DC"): [("dc/dc_boot.bin", "e10c53c2f8b90bab96ead2d368858623")],
    ("yabasanshiro", "SS"): [("saturn_bios.bin", "af5828fdff51384f99b3c4926be27762")],
    ("prosystem", "ATARI7800"): [("7800 BIOS (U).rom", "0763f1ffb006ddbe32e52d497ee848ae")],
    ("mednafenlynx", "LYNX"): [("lynxboot.img", "fcd403db69f54290b51035d82f835e7b", True)],
    # pcsx_rearmed can use an HLE BIOS. These are alternatives in order of priority.
    ("pcsxrearmed", "PS"): [
        ("PSXONPSP660.bin", "c53ca5908936d412331790f4426c6c33"),
        ("scph101.bin", "6e3735ff4c7dc899ee98981385f6f3d0"),
        ("scph7001.bin", "1e68c231d0896b7eadcad1d7d8e76129"),
        ("scph5501.bin", "490f666e1afb15b7362b406ed1cea246"),
        ("scph1001.bin", "924e392ed05558ffdb115408c263dccf"),
    ],
    # beetle_pce_fast, libretro-core-info/mednafen_supergrafx_libretro.info
    ("mednafenpcefast", "PCE"): [_PCE], ("mednafenpce", "PCE"): [_PCE],
    ("mednafensupergrafx", "PCE"): [_PCE],
    # beetle_saturn, beetle_psx, picodrive
    ("mednafensaturn", "SS"): [
        ("sega_101.bin", "85ec9ca47d8f6807718151cbcca8b964", True, "JP"),
        ("mpr-17933.bin", "3240872c70984b6cbfda1586cab68dbe", True, "US / EU"),
    ],
    ("mednafenpsx", "PS"): [
        ("scph5500.bin", "8dd7d5296a650fac7319bce665a6a53c", True, "JP"),
        ("scph5501.bin", "490f666e1afb15b7362b406ed1cea246", True, "US"),
        ("scph5502.bin", "32736f17079d0b2b7024407c39bd3050", True, "EU"),
    ],
    ("picodrive", "SEGACD"): [
        ("bios_CD_E.bin", "e66fa1dc5820d254611fdcdba0662372", True, "EU"),
        ("bios_CD_U.bin", "2efd74e3232ff260e371b99f84024f7f", True, "US"),
        ("bios_CD_J.bin", "278a9397d192149e84e820ac621a8edd", True, "JP"),
    ],
}
_ALIASES = {"beetlepsx": "mednafenpsx", "beetlepsxhw": "mednafenpsx",
            "mednafenpsxhw": "mednafenpsx", "beetlesaturn": "mednafensaturn",
            "beetlelynx": "mednafenlynx", "beetlepcefast": "mednafenpcefast"}

# PSP games use PPSSPP's built-in firmware emulation. Match the default
# launcher exactly, never just a card's Emus folder or an alternate launcher.
# https://www.ppsspp.org/docs/faq/ and https://docs.libretro.com/library/ppsspp/
_PPSSPP = {"ppsspp", "ppsspp performance mode", "ppssppsdl",
           "ppsspp (standalone)", "ppsspp (libretro)", "ppsspp_libretro"}


def _directory(root):
    """Only interpret safe, card-local RetroArch paths. Never expand shell variables."""
    for cfg in ("RetroArch/retroarch.cfg", "RetroArch/.retroarch/retroarch.cfg"):
        file = transfer._path(root, cfg)
        if not file.is_file():
            continue
        if file.stat().st_size > 1024 * 1024:
            return None
        with file.open("rb") as stream:
            text = stream.read(1024 * 1024).decode("utf-8-sig", "replace")
        if re.search(r'(?im)^\s*systemfiles_in_content_dir\s*=\s*"?true', text):
            return None
        match = re.search(r'(?m)^\s*system_directory\s*=\s*"([^"\r\n]+)"', text)
        if not match or match[1] == "default":
            break
        path = match[1].rstrip("/")
        if path.startswith("/mnt/SDCARD/"):
            path = path[len("/mnt/SDCARD/"):]
        elif not path.startswith("/"):
            path = cfg.rsplit("/", 1)[0] + "/" + path.removeprefix("./")
        if re.fullmatch(r"[\w /.-]+", path):
            transfer._path(root, path)
            return path
        return None
    return "RetroArch/.retroarch/system"


def _file(root, directory, system, engine, filename, expected, required=False, scope=""):
    rel = f"{directory}/{filename}" if directory else filename
    status, digest = "unknown", ""
    if directory:
        try:
            path = transfer._path(root, rel)
            info = path.lstat()
            if stat.S_ISREG(info.st_mode) and not library._link(info) and info.st_size <= 16 * 1024 * 1024:
                with path.open("rb") as stream:
                    raw = stream.read(16 * 1024 * 1024 + 1)
                if len(raw) == info.st_size:
                    digest = hashlib.md5(raw, usedforsecurity=False).hexdigest()
                    status = "ok" if digest == expected else "mismatch"
        except FileNotFoundError:
            status = "missing"
        except (OSError, transfer.TransferError):
            pass
    return Check(system, engine, rel, expected, digest, status, required, scope)


def inspect(root: Path, system: str = "", path: Path | None = None):
    """Return individual checks for the installed cores, including unmapped systems."""
    if not root or not library.is_card(root):
        return []
    token = transfer.card_token(root)
    systems = {system: ()} if system else library.systems(root)
    engines = emulators.read_emulators(root, systems)
    try:
        folder = _directory(root)
    except (OSError, transfer.TransferError):
        folder = None
    results = []
    for code, emulator in engines.items():
        engine = emulator.engine
        key = re.sub("[^a-z0-9]", "", engine.lower())
        profile = _PROFILES.get((_ALIASES.get(key, key), code.upper()))
        if not profile:
            no_bios = code.upper() == "PSP" and engine.casefold() in _PPSSPP
            results.append(Check(code, engine, "", "", "", "not_needed" if no_bios else "unmapped"))
            continue
        ext = payload_extension(path) if code.upper() in ("FC", "PCE") else ""
        if ((code.upper() == "FC" and ext in (".nes", ".unf", ".unif"))
                or (code.upper() == "PCE" and ext == ".pce")):
            continue
        for row in profile:
            results.append(_file(root, folder, code, engine, *row))
    transfer._check(root, token)
    return results


def describe(row, lang):
    if not row.path:
        return tr(lang, row.status)
    role = tr(lang, "required" if row.required else "optional")
    if row.scope:
        role += f" ({row.scope})"
    return f"{role} · {tr(lang, row.status)} · {Path(row.path).name}"


def _review_label(lang):
    return f"BIOS · {tr(lang, 'review')} · "


def needs_review(message: str, lang: str) -> bool:
    """Only an unresolved required firmware check asks for explicit review."""
    return bool(message and message.startswith(_review_label(lang)))


def summary(root: Path, system: str, lang: str, path: Path | None = None) -> str:
    """Advisory. A missing optional BIOS must never block a game installation."""
    try:
        rows = inspect(root, system, path)
    except (OSError, transfer.TransferError):
        return "BIOS · " + tr(lang, "unknown")
    if not rows:
        return ""
    if len(rows) > 1 and rows[0].engine.lower().replace(" ", "") in ("pcsxrearmed", "pcsx_rearmed"):
        rows = [next((row for row in rows if row.status != "missing"), rows[0])]
    warning = any(row.required and row.status != "ok" for row in rows)
    prefix = _review_label(lang) if warning else "BIOS · "
    return prefix + " / ".join(describe(row, lang) for row in rows)
