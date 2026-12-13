"""Read-only Linux metrics using the already authenticated SFTP session."""
from dataclasses import dataclass
import re
import struct

from .wifi_link import CARD_ROOT


@dataclass(frozen=True)
class Sample:
    battery: int | None
    charging: str | None
    ticks: tuple[int, int] | None
    cpu: int | None
    memory: tuple[int, int] | None  # used, total
    temperature: float | None
    firmware: str | None
    card: tuple[int, int] | None  # available, total


def _text(sftp, path, limit=128):
    # procfs reports a file length of zero. Read a small prefix rather than stat.
    try:
        with sftp.open(path, "rb") as file:
            return file.read(limit).decode("ascii", errors="replace").strip()
    except OSError:
        return ""


def _number(value):
    if re.fullmatch(r"[0-9]{1,19}", value):
        return int(value)
    return None


def _battery(sftp):
    base = "/sys/class/power_supply"
    try:
        names = sftp.listdir(base)
    except OSError:
        names = ["battery", "axp2202-battery", "axp803-battery"]
    for name in names[:16]:
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,48}", name):
            continue
        percent = _number(_text(sftp, f"{base}/{name}/capacity"))
        if percent is not None and percent <= 100:
            status = _text(sftp, f"{base}/{name}/status").lower()
            return percent, {"charging": "charging", "full": "full",
                             "discharging": "on_battery", "not charging": "idle"}.get(status)
    return None, None


def _memory(text):
    fields = dict(re.findall(r"^(MemTotal|MemAvailable|MemFree|Buffers|Cached):"
                             r"[ \t]+(\d{1,16})[ \t]+kB", text, re.M))
    if "MemTotal" not in fields or not ("MemAvailable" in fields or "MemFree" in fields):
        return None
    total = int(fields["MemTotal"])
    if "MemAvailable" in fields:
        available = int(fields["MemAvailable"])
    else:
        available = sum(int(fields.get(key, 0)) for key in ("MemFree", "Buffers", "Cached"))
    if 0 <= available <= total and total:
        return (total - available) * 1024, total * 1024
    return None


def _cpu(text, previous):
    line = text.partition("\n")[0].split()
    if len(line) < 5 or line[0] != "cpu":
        return None, None
    values = [_number(x) for x in line[1:9]]  # guest times are included in user time
    if None in values:
        return None, None
    total, idle = sum(values), sum(values[3:5])
    ticks = (total, idle)
    if previous:
        elapsed, resting = total - previous[0], idle - previous[1]
        if elapsed > 0 and 0 <= resting <= elapsed:
            return ticks, round(100 * (elapsed - resting) / elapsed)
    return ticks, None


def _card(sftp):
    # Paramiko 5.1 does not expose OpenSSH's read-only statvfs extension directly.
    from paramiko.sftp import CMD_EXTENDED, CMD_EXTENDED_REPLY
    try:
        reply, payload = sftp._request(CMD_EXTENDED, "statvfs@openssh.com", CARD_ROOT)
        if reply != CMD_EXTENDED_REPLY:
            return None
        raw = payload.get_remainder()
        if len(raw) != 88:
            return None
        _, unit, blocks, free, available, *_ = struct.unpack(">11Q", raw)
        if 0 <= available <= free <= blocks and 0 < blocks * unit < 2**63:
            return unit * available, unit * blocks
    except (OSError, AttributeError):
        pass
    return None


def sample(sftp, previous=None):
    """Missing procfs, sysfs, version or statvfs support degrades per field."""
    battery, status = _battery(sftp)
    ticks, cpu = _cpu(_text(sftp, "/proc/stat", 512), previous)
    memory = _memory(_text(sftp, "/proc/meminfo", 2048))
    temp = _text(sftp, "/sys/class/thermal/thermal_zone0/temp")
    celsius = int(temp) / 1000 if re.fullmatch(r"-?[0-9]{1,6}", temp) else None
    if celsius is not None and not -50 <= celsius <= 150:
        celsius = None
    firmware = _text(sftp, "/etc/version")
    if not re.fullmatch(r"[vV]?\d{1,4}(?:\.\d{1,8}){1,4}(?:[-_+ ][\w.-]{1,24})?", firmware):
        firmware = None
    return Sample(battery, status, ticks, cpu, memory, celsius, firmware, _card(sftp))
