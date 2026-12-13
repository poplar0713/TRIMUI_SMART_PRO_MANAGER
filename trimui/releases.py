"""Read only the manager's public GitHub releases and verify a staged update."""
from contextlib import contextmanager
from dataclasses import dataclass
import hashlib
from http.client import HTTPException
import json
import os
from pathlib import Path
import re
from threading import Event
from typing import Callable
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener


_REPO = "poplar0713/TRIMUI_SMART_PRO_MANAGER"
_API = f"https://api.github.com/repos/{_REPO}/releases/latest"
_RELEASES = f"https://github.com/{_REPO}/releases"
LATEST_PAGE = f"{_RELEASES}/latest"
ASSET_NAME = "TRIMUI-Manager.exe"
_MAX_JSON = 512 * 1024
_MAX_SIZE = 160 * 1024 * 1024
_VERSION = re.compile(r"(?:0|[1-9][0-9]{0,8})(?:\.(?:0|[1-9][0-9]{0,8})){2}")


class ReleaseError(Exception):
    def __init__(self, code: str):
        self.code = code
        super().__init__(code)


@dataclass(frozen=True)
class Release:
    tag: str
    size: int
    sha256: str

    def __post_init__(self):
        if not (isinstance(self.tag, str) and self.tag.startswith("v")
                and _VERSION.fullmatch(self.tag[1:])
                and type(self.size) is int and 0 < self.size <= _MAX_SIZE
                and isinstance(self.sha256, str) and re.fullmatch("[0-9a-f]{64}", self.sha256)):
            raise ReleaseError("invalid")

    @property
    def page(self) -> str:
        return f"{_RELEASES}/tag/{self.tag}"

    @property
    def url(self) -> str:
        return f"{_RELEASES}/download/{self.tag}/{ASSET_NAME}"

    def newer_than(self, version: str) -> bool:
        version = version.removeprefix("v")
        if not _VERSION.fullmatch(version):
            raise ReleaseError("invalid")
        return tuple(map(int, self.tag[1:].split("."))) > tuple(map(int, version.split(".")))


class _AssetRedirect(HTTPRedirectHandler):
    """Metadata must be direct. Permit only GitHub's single asset-host hop."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if (not req.full_url.startswith(_RELEASES + "/download/")
                or not newurl.startswith("https://release-assets.githubusercontent.com/")):
            fp.close()
            raise ReleaseError("invalid")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _open(url):
    accept = "application/vnd.github+json" if url == _API else "application/octet-stream"
    request = Request(url, headers={"User-Agent": "TRIMUI-Smart-Pro-Manager", "Accept": accept})
    try:
        # urllib uses the operating system's trusted roots and verifies the host.
        response = build_opener(_AssetRedirect).open(request, timeout=10)
    except HTTPError as exc:
        exc.close()
        raise ReleaseError("network") from exc
    except (OSError, HTTPException, ValueError) as exc:
        raise ReleaseError("network") from exc
    if response.status != 200:
        response.close()
        raise ReleaseError("invalid")
    return response


def _read(response, limit):
    try:
        return response.read(limit)
    except (OSError, HTTPException) as exc:
        raise ReleaseError("network") from exc


def fetch_latest() -> Release:
    with _open(_API) as response:
        body = _read(response, _MAX_JSON + 1)
    if len(body) > _MAX_JSON:
        raise ReleaseError("invalid")
    try:
        data = json.loads(body)
        if (data["draft"] is not False or data["prerelease"] is not False
                or not isinstance(data["assets"], list)):
            raise ReleaseError("invalid")
        asset, = [a for a in data["assets"] if a["name"] == ASSET_NAME]
        algorithm, digest = asset["digest"].split(":")
        release = Release(data["tag_name"], asset["size"], digest)
        if (algorithm != "sha256" or asset["state"] != "uploaded"
                or asset["browser_download_url"] != release.url):
            raise ReleaseError("invalid")
        return release
    except (ValueError, TypeError, KeyError, AttributeError, RecursionError) as exc:
        raise ReleaseError("invalid") from exc


@contextmanager
def _new_file(destination):
    """Remove failed downloads, but never remove a pre-existing file."""
    try:
        output = destination.open("x+b")
        try:
            with output:
                yield output
        except Exception:
            destination.unlink(missing_ok=True)
            raise
    except OSError as exc:
        raise ReleaseError("disk") from exc


def download(release: Release, destination: Path, report: Callable[[int, int], None],
             cancel: Event) -> None:
    """Keep the staged file only after a verified read-back."""
    if cancel.is_set():
        raise ReleaseError("cancelled")
    with _open(release.url) as response:
        length = response.headers.get("Content-Length")
        if length is not None and length != str(release.size):
            raise ReleaseError("invalid")
        with _new_file(destination) as output:
            total = 0
            while not cancel.is_set():
                chunk = _read(response, min(128 * 1024, release.size - total + 1))
                if not chunk:
                    break
                total += len(chunk)
                if total > release.size:
                    raise ReleaseError("invalid")
                output.write(chunk)
                report(total, release.size)
            if cancel.is_set():
                raise ReleaseError("cancelled")
            if total != release.size:
                raise ReleaseError("invalid")
            output.flush()
            os.fsync(output.fileno())
            output.seek(0)
            if hashlib.file_digest(output, "sha256").hexdigest() != release.sha256:
                raise ReleaseError("invalid")
            if cancel.is_set():
                raise ReleaseError("cancelled")
