"""Discover TrimUI devices via LAN service advertisements, without polling hosts."""
from dataclasses import asdict, dataclass
import hashlib
import json
import re
from threading import Event
from time import monotonic

from .wifi_link import valid_host


_TYPES = ("_trimui._tcp.local.", "_sftp-ssh._tcp.local.", "_ssh._tcp.local.")
_PROFILE = "wifi/handheld"


@dataclass(frozen=True)
class Handheld:
    address: str
    port: int
    service: str = ""

    @property
    def endpoint(self):
        return f"{self.address}:{self.port}"


@dataclass(frozen=True)
class Pairing:
    device: Handheld
    fingerprint: str

    def recognizes(self, candidate):
        return (candidate.endpoint == self.device.endpoint or
                bool(self.device.service and candidate.service == self.device.service))


def load_pairing(settings):
    """Use a single opt-in record. Never store credentials or mDNS names."""
    try:
        saved = json.loads(settings.value(_PROFILE, ""))
        pin = saved["fingerprint"]
        device = Handheld(**saved["device"])
        if (isinstance(device.address, str) and valid_host(device.address)
                and type(device.port) is int and 1 <= device.port <= 65535
                and (device.service == "" or re.fullmatch(r"[0-9a-f]{64}", device.service))
                and re.fullmatch(r"[\w.@+-]{1,80}\nSHA256:[A-Za-z0-9+/]{43}", pin)):
            return Pairing(device, pin)
    except (TypeError, ValueError, KeyError, RecursionError):
        pass
    return None


def store_pairing(settings, pairing):
    if pairing is None:
        settings.remove(_PROFILE)
    else:
        settings.setValue(_PROFILE, json.dumps(asdict(pairing)))


def _supported(kind, name):
    if (kind not in _TYPES or not name.endswith(kind) or len(name) > 255
            or any(not c.isprintable() for c in name)):
        return False
    # A broad SSH announcement alone does not make a device a TrimUI.
    return kind == _TYPES[0] or bool(re.search(
        r"trim[ _-]?ui|tg5040|crossmix|nextui", name[:-len(kind)], re.I))


def _advertised(kind, name, port, addresses):
    if not _supported(kind, name) or type(port) is not int or not 1 <= port <= 65535:
        return []
    # This stable tag is a routing hint only. A matching host key is still required.
    tag = hashlib.sha256(name.casefold().encode()).hexdigest()
    return [Handheld(ip, port, tag) for ip in addresses if isinstance(ip, str) and valid_host(ip)]


def discover(seconds=2.5):
    """Browse matching mDNS service names on this network for a bounded time."""
    from zeroconf import IPVersion, ServiceBrowser, ServiceStateChange, Zeroconf

    found = {}
    stop = Event()
    deadline = monotonic() + seconds

    def changed(zeroconf, service_type, name, state_change):
        if stop.is_set() or not _supported(service_type, name):
            return
        if state_change is ServiceStateChange.Removed:
            found.pop(name, None)
            return
        if len(found) >= 32:
            return
        remaining = int((deadline - monotonic()) * 1000)
        if remaining > 0:
            info = zeroconf.get_service_info(service_type, name, timeout=min(500, remaining))
            if info:
                found[name] = _advertised(service_type, name, info.port,
                                          info.parsed_addresses(IPVersion.V4Only))

    with Zeroconf(ip_version=IPVersion.V4Only) as network:
        browser = ServiceBrowser(network, list(_TYPES), handlers=[changed])
        try:
            stop.wait(max(0, deadline - monotonic()))
        finally:
            stop.set()
            browser.cancel()
    # Some handhelds advertise more than one service. Prefer the TrimUI service.
    result = {}
    for kind in _TYPES:
        for name, devices in sorted(found.items()):
            if name.endswith(kind):
                for device in devices:
                    result.setdefault(device.endpoint, device)
    return sorted(result.values(), key=lambda item: item.endpoint)


def reconnect_target(pairing, candidates):
    """Follow a changed address only for an unambiguous, known service."""
    tag = pairing.device.service
    matching = [device for device in candidates if tag and device.service == tag]
    if len(matching) == 1:
        return matching[0]
    if not tag:
        for device in candidates:
            if device.endpoint == pairing.device.endpoint:
                return device
    return pairing.device
