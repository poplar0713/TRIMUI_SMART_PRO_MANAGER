"""One hand-approved SFTP session. No shell commands, discovery, or credential store."""
from __future__ import annotations

import base64
from contextlib import suppress
from dataclasses import dataclass
import hashlib
from ipaddress import IPv4Address, IPv4Network
import os
from pathlib import Path, PurePosixPath
import shutil
import socket
import stat
from threading import Timer
import uuid

from .library import BIOS, DESCRIPTORS, _FORMATS, _SAVE, _LIBRETRO
from .rom_formats import check_header
from .transfer import TransferError, _absolute, _parts
from .zip_check import check_zip


_LAN = tuple(map(IPv4Network, ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16")))
CARD_ROOT = "/mnt/SDCARD"
_ROOTS = ("Roms", "RetroArch/.retroarch/saves", "RetroArch/.retroarch/states",
          "Emus/NDS/drastic/backup", "Emus/NDS/drastic/savestates", ".config/ppsspp/PSP/PPSSPP_STATE")
_CHUNK = 128 * 1024


def valid_host(host):
    try:
        address = IPv4Address(host)
    except ValueError:
        return False
    return any(address in network for network in _LAN)


def negotiate(host, port):
    """Get the host key before accepting any password or requesting authentication."""
    if not valid_host(host) or not 1 <= port <= 65535:
        raise TransferError("address")
    import paramiko

    sock = socket.create_connection((host, port), timeout=8)
    transport = None
    try:
        transport = paramiko.Transport(sock)
        transport.banner_timeout = transport.auth_timeout = 10
        transport.start_client(timeout=10)
        key = transport.get_remote_server_key()
        digest = base64.b64encode(hashlib.sha256(key.asbytes()).digest()).decode("ascii").rstrip("=")
        return transport, f"{key.get_name()}\nSHA256:{digest}"
    except Exception:
        if transport is not None:
            transport.close()
        sock.close()
        raise


def login(transport, username, password):
    """Authenticate only on the connection whose key was confirmed by the user."""
    import paramiko

    # Some devices allow SSH but don't answer SFTP subsystem requests.
    deadline = Timer(25, transport.close)
    deadline.daemon = True
    deadline.start()
    try:
        transport.auth_password(username, password, fallback=False)
        if not transport.is_authenticated():
            raise TransferError("auth")
        channel = transport.open_session(timeout=8)
        channel.settimeout(12)
        channel.invoke_subsystem("sftp")
        sftp = paramiko.SFTPClient(channel)
        return sftp, listing(sftp, ())
    except Exception as exc:
        transport.close()
        if isinstance(exc, paramiko.AuthenticationException):
            raise TransferError("auth") from None
        raise
    finally:
        deadline.cancel()


def _name(value):
    if (not isinstance(value, str) or value.startswith(".") or len(value) > 255
            or len(_parts(value)) != 1 or any("\u202a" <= c <= "\u202e" or
            "\u2066" <= c <= "\u2069" for c in value)):
        raise TransferError("unsafe_name")
    return value


def _directory(sftp, folder):
    if not folder or folder[0] not in _ROOTS or len(folder) > 20:
        raise TransferError("unsafe_name")
    # Only the hard-coded save roots may contain hidden folders.
    parts = [*CARD_ROOT[1:].split("/"), *folder[0].split("/"), *map(_name, folder[1:])]
    path = ""
    for part in parts:
        path += "/" + part
        if not stat.S_ISDIR(sftp.lstat(path).st_mode):
            raise TransferError("unsafe_name")
    return path


def _allowed(folder, filename):
    filename = _name(filename).casefold()
    suffix = PurePosixPath(filename).suffix[1:]
    if folder[0] == "Roms":
        return (len(folder) > 1 and filename not in BIOS and suffix not in DESCRIPTORS and
                suffix in _FORMATS.get(folder[1].upper(), "").split())
    return bool(_SAVE.fullmatch(filename) or _LIBRETRO.fullmatch(filename) or suffix == "ppst")


@dataclass(frozen=True)
class Entry:
    name: str
    size: int | None = None  # A directory has no size.


def listing(sftp, folder):
    if not folder:
        _directory(sftp, ("Roms",))
        found = [Entry("Roms")]
        for root in _ROOTS[1:]:
            try:
                _directory(sftp, (root,))
            except (OSError, TransferError):
                continue
            found.append(Entry(root))
        return found

    path = _directory(sftp, folder)
    entries = []
    for item in sftp.listdir_attr(path):
        try:
            name = _name(item.filename)
        except TransferError:
            continue
        if stat.S_ISDIR(item.st_mode):
            if folder == ("Roms",) and name.upper() not in _FORMATS:
                continue
            entries.append(Entry(name))
        elif stat.S_ISREG(item.st_mode) and _allowed(folder, name):
            entries.append(Entry(name, item.st_size))
    return sorted(entries, key=lambda entry: (entry.size is not None, entry.name.casefold()))


def _cancelled(cancel):
    if cancel.is_set():
        raise TransferError("stopped")


def _read(source, destination, size, cancel, report=None):
    digest = hashlib.sha256()
    done = 0
    while done < size:
        _cancelled(cancel)
        chunk = source.read(min(_CHUNK, size - done))
        if not chunk:
            raise TransferError("verify")
        if done == 0 and chunk.startswith((b"MZ", b"\x7fELF", b"#!")):
            raise TransferError("filetype")
        digest.update(chunk)
        if destination is not None:
            destination.write(chunk)
        done += len(chunk)
        if report:
            report(done if destination is not None else size + done, 2 * size)
    if source.read(1):
        raise TransferError("verify")
    return digest.digest()


def download(sftp, folder, filename, local: Path, cancel, report, *, expected=None):
    directory = _directory(sftp, folder)
    if not _allowed(folder, filename):
        raise TransferError("filetype")
    source = directory + "/" + filename
    info = sftp.lstat(source)
    if not stat.S_ISREG(info.st_mode) or info.st_size <= 0:
        raise TransferError("filetype")
    target = _absolute(local / filename)
    if target.exists():
        raise TransferError("exists")
    if info.st_size > shutil.disk_usage(local).free:
        raise TransferError("err_space")
    temporary = target.with_name(f".trimui-{uuid.uuid4().hex}.part")
    with sftp.open(source, "rb") as remote:
        output = temporary.open("x+b")
        try:
            with output:
                digest = _read(remote, output, info.st_size, cancel, report)
                if expected is not None and digest != expected:
                    raise TransferError("verify")
                output.flush()
                os.fsync(output.fileno())
                output.seek(0)
                if digest != _read(output, None, info.st_size, cancel, report):
                    raise TransferError("verify")
            current = sftp.lstat(source)
            if (current.st_size, current.st_mtime) != (info.st_size, info.st_mtime):
                raise TransferError("verify")
            _cancelled(cancel)
            if os.name == "nt":
                os.rename(temporary, target)  # Windows rename never replaces.
            else:
                os.link(temporary, target)
        finally:
            temporary.unlink(missing_ok=True)


def _absent(sftp, target):
    try:
        sftp.lstat(target)
    except FileNotFoundError:
        return
    raise TransferError("exists")


def _check_upload(folder, source, size, cancel):
    if not _allowed(folder, source.name) or not size:
        raise TransferError("filetype")
    if folder[0] == "Roms":
        system = folder[1].upper()
        ext = source.suffix[1:].casefold()
        if ext == "zip":
            result = check_zip(source, system, tuple(_FORMATS[system].split()), cancel)
        else:
            with source.open("rb") as stream:
                result = check_header(ext, stream.read(65536), size)
        _cancelled(cancel)
        if result not in ("header", "zip_ok", "unknown", "zip_basic"):
            raise TransferError("filetype")


def upload(sftp, folder, local: Path, cancel, report, *, expected=None):
    directory = _directory(sftp, folder)
    source = _absolute(local)
    info = source.lstat()
    if not stat.S_ISREG(info.st_mode):
        raise TransferError("filetype")
    _check_upload(folder, source, info.st_size, cancel)
    target = directory + "/" + source.name
    _absent(sftp, target)
    temporary = directory + f"/.trimui-{uuid.uuid4().hex}.part"
    _cancelled(cancel)
    with source.open("rb") as stream:
        output = sftp.open(temporary, "wx")
        try:
            with output:
                digest = _read(stream, output, info.st_size, cancel, report)
                if expected is not None and digest != expected:
                    raise TransferError("verify")
            with sftp.open(temporary, "rb") as remote:
                if digest != _read(remote, None, info.st_size, cancel, report):
                    raise TransferError("verify")
            current = source.stat()
            if (current.st_size, current.st_mtime_ns) != (info.st_size, info.st_mtime_ns):
                raise TransferError("verify")
            _directory(sftp, folder)
            _absent(sftp, target)
            _cancelled(cancel)
            # Standard SFTP rename rejects existing names. Never use posix_rename.
            sftp.rename(temporary, target)
        except Exception:
            with suppress(Exception):
                sftp.remove(temporary)
            raise


@dataclass(frozen=True)
class SaveChange:
    name: str
    action: str
    digest: bytes | None = None


def compare_saves(sftp, folder, local: Path, cancel, report):
    """Compare one pair of folders. The result is only a preview and never writes."""
    if not folder or folder[0] == "Roms":
        raise TransferError("filetype")
    directory = _directory(sftp, folder)
    local = _absolute(local)
    names = {}
    for entry in listing(sftp, folder):
        if entry.size is not None:
            names.setdefault(entry.name.casefold(), ([], []))[0].append(entry.name)
    for child in local.iterdir():
        _cancelled(cancel)
        if child.name.startswith("."):
            continue
        try:
            if _allowed(folder, child.name):
                names.setdefault(child.name.casefold(), ([], []))[1].append(child.name)
        except TransferError:
            continue
    plan = []
    for i, (_, (remote_names, local_names)) in enumerate(sorted(names.items()), 1):
        _cancelled(cancel)
        name = (remote_names or local_names)[0]
        remote_digest = local_digest = None
        try:
            if len(remote_names) > 1 or len(local_names) > 1:
                raise TransferError("unsafe_name")
            if remote_names:
                remote = directory + "/" + remote_names[0]
                info = sftp.lstat(remote)
                if not stat.S_ISREG(info.st_mode) or not info.st_size:
                    raise TransferError("filetype")
                with sftp.open(remote, "rb") as stream:
                    remote_digest = _read(stream, None, info.st_size, cancel)
            if local_names:
                source = _absolute(local / local_names[0])
                info = source.lstat()
                if not stat.S_ISREG(info.st_mode) or not info.st_size:
                    raise TransferError("filetype")
                with source.open("rb") as stream:
                    local_digest = _read(stream, None, info.st_size, cancel)
        except TransferError as error:
            if error.code == "stopped":
                raise
            plan.append(SaveChange(name, "conflict"))
        else:
            if remote_digest is None:
                _absent(sftp, directory + "/" + name)
                plan.append(SaveChange(name, "to_device", local_digest))
            elif local_digest is None:
                plan.append(SaveChange(name, "to_pc", remote_digest))
            else:
                plan.append(SaveChange(name, "unchanged" if local_digest == remote_digest else "conflict"))
        report(i, len(names))
    return plan


def sync_saves(sftp, folder, local, plan, cancel, report):
    """Copy only explicitly reviewed, one-sided files. Never resolve conflicts by date."""
    if not folder or folder[0] == "Roms":
        raise TransferError("filetype")
    pending = [row for row in plan if row.action in ("to_pc", "to_device")]
    copied = 0
    for row in pending:
        _cancelled(cancel)
        if not row.digest or not _allowed(folder, row.name):
            raise TransferError("filetype")
        if row.action == "to_pc":
            download(sftp, folder, row.name, local, cancel, None, expected=row.digest)
        else:
            upload(sftp, folder, local / row.name, cancel, None, expected=row.digest)
        copied += 1
        report(copied, len(pending))
    return copied
