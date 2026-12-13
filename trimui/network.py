"""Checks of the public services used by the packaged Windows app."""
import socket
import ssl
from urllib.error import HTTPError, URLError


def failure_key(error):
    """Keep only a translated message ID, never URLs or exception details."""
    # The updater wraps transport errors in ReleaseError.
    for _ in range(4):
        if isinstance(error, HTTPError):
            headers = error.headers or {}
            if error.code == 429 or (error.code == 403 and (
                    headers.get("X-RateLimit-Remaining") == "0" or "Retry-After" in headers)):
                return "net_limit"
            return None
        if isinstance(error, ssl.SSLError):
            return "net_tls"
        if isinstance(error, socket.gaierror):
            return "net_dns"
        if isinstance(error, TimeoutError):
            return "net_timeout"
        error = error.reason if isinstance(error, URLError) else getattr(error, "__cause__", None)
        if error is None:
            break
    return None


def check_services():
    """Opt-in live smoke test. No card, user settings, game names or installs."""
    from . import art_catalog, device, releases, identify

    failures = 0
    for flag, check in ((1, releases.fetch_latest), (2, device.latest_firmware), (16, identify.check_service)):
        try:
            check()
        except Exception:
            failures |= flag
    try:
        catalog = art_catalog.catalog("ATARI2600", "box")
        source = next(iter(catalog.values()))[0]
    except Exception:
        return failures | 4
    try:
        # load() checks the Git object hash and decodes the PNG in memory.
        art_catalog.load(None, None, source)
    except Exception:
        failures |= 8
    return failures
