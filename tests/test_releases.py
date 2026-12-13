"""Offline release tests with synthetic payloads, never executable programs."""
import hashlib
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event
import unittest
from unittest.mock import Mock, patch
from urllib.request import Request

from trimui import releases
from trimui.releases import ASSET_NAME, Release, ReleaseError, download, fetch_latest


DATA = b"throwaway" * 20000
RELEASE = Release("v1.10.2", len(DATA), hashlib.sha256(DATA).hexdigest())


def metadata():
    return {
        "draft": False, "prerelease": False, "tag_name": RELEASE.tag,
        "assets": [{"name": ASSET_NAME, "size": RELEASE.size, "state": "uploaded",
                    "digest": "sha256:" + RELEASE.sha256, "browser_download_url": RELEASE.url}],
    }


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.open = self.enterContext(patch("trimui.releases.build_opener")).return_value.open
        self.path = Path(self.enterContext(TemporaryDirectory())) / "검증용.tmp"
        self.report = Mock()
        self.cancel = Event()

    def serve(self, data, headers=None):
        response = io.BytesIO(data)
        response.headers = headers or {}
        response.status = 200
        self.open.return_value = response
        return response

    def assert_invalid(self, data):
        self.serve(json.dumps(data).encode() if isinstance(data, dict) else data)
        with self.assertRaises(ReleaseError) as caught:
            fetch_latest()
        self.assertEqual(caught.exception.code, "invalid")

    def test_latest_and_numeric_order(self):
        self.serve(json.dumps(metadata()).encode())
        result = fetch_latest()
        self.assertEqual(result, RELEASE)
        request = self.open.call_args.args[0]
        self.assertEqual(request.full_url,
                         "https://api.github.com/repos/poplar0713/TRIMUI_SMART_PRO_MANAGER/releases/latest")
        self.assertFalse(request.has_header("Authorization"))
        self.assertGreater(self.open.call_args.kwargs["timeout"], 0)
        self.assertTrue(result.newer_than("1.9.32"))
        self.assertTrue(result.newer_than("v1.10.1"))
        self.assertFalse(result.newer_than("v1.10.2"))
        self.assertFalse(result.newer_than("2.0.0"))

    def test_only_stable_release_tags_and_complete_metadata(self):
        for bad in (b"{}", b"[]", b"{", b"\xff\xfe\x80", b" " * (releases._MAX_JSON + 1)):
            self.assert_invalid(bad)
        for tag in ("1.1.2", "v1.2", "v1.2.3-rc1", "v1.2.3/extra", "v1.2.03", None):
            self.assert_invalid(dict(metadata(), tag_name=tag))
        for key in ("draft", "prerelease"):
            self.assert_invalid(dict(metadata(), **{key: True}))
        self.assert_invalid(dict(metadata(), assets=metadata()["assets"] * 2))

    def test_reject_other_urls_assets_sizes_and_digests(self):
        for key, value in (
            ("browser_download_url", "https://example.org/file"),
            ("browser_download_url", RELEASE.url.replace(RELEASE.tag, "v1.0.0")),
            ("name", "other.exe"), ("state", "starter"), ("size", 0), ("size", True),
            ("size", 160 * 1024 * 1024 + 1), ("digest", None), ("digest", RELEASE.sha256),
            ("digest", "md5:" + RELEASE.sha256), ("digest", "sha256:" + "g" * 64),
        ):
            data = metadata()
            data["assets"][0][key] = value
            self.assert_invalid(data)

    def test_redirects_restricted_to_asset_host_from_download_url(self):
        redirect = releases._AssetRedirect()
        host = "release-assets.githubusercontent.com"
        allowed = f"https://{host}/asset"
        target = redirect.redirect_request(Request(RELEASE.url), Mock(), 302, "", {}, allowed)
        self.assertEqual(target.full_url, allowed)
        for source, url in (
            (releases._API, allowed), (allowed, allowed), (RELEASE.url, f"http://{host}/asset"),
            (RELEASE.url, f"https://{host}.example.org/"), (RELEASE.url, f"https://{host}@example.org/"),
        ):
            with self.assertRaises(ReleaseError):
                redirect.redirect_request(Request(source), Mock(), 302, "", {}, url)

    def copy(self):
        download(RELEASE, self.path, self.report, self.cancel)

    def assert_failure(self, code):
        with self.assertRaises(ReleaseError) as caught:
            self.copy()
        self.assertEqual(caught.exception.code, code)
        self.assertFalse(self.path.exists())

    def test_verified_stream_and_no_overwrite(self):
        self.serve(DATA, {"Content-Length": str(len(DATA))})
        self.copy()
        self.assertEqual(self.open.call_args.args[0].full_url, RELEASE.url)
        self.assertEqual(self.path.read_bytes(), DATA)
        self.assertGreater(self.report.call_count, 1)
        self.report.assert_called_with(len(DATA), len(DATA))
        self.serve(DATA)
        self.path.write_bytes(b"do not overwrite")
        with self.assertRaises(ReleaseError) as caught:
            self.copy()
        self.assertEqual(caught.exception.code, "disk")
        self.assertEqual(self.path.read_bytes(), b"do not overwrite")

    def test_integrity_and_size_failures_leave_no_file(self):
        for body in (DATA[:-1], DATA + b"!", b"!" + DATA[1:]):
            self.serve(body)
            self.assert_failure("invalid")
        self.serve(DATA, {"Content-Length": "10"})
        self.assert_failure("invalid")
        self.serve(DATA).status = 206
        self.assert_failure("invalid")

    def test_cancellation_before_and_during_download(self):
        self.cancel.set()
        self.assert_failure("cancelled")
        self.open.assert_not_called()
        self.cancel.clear()
        self.serve(DATA)
        self.report.side_effect = lambda *_: self.cancel.set()
        self.assert_failure("cancelled")

    def test_network_and_disk_failures(self):
        response = self.serve(DATA)
        response.read = Mock(side_effect=[DATA[:10], TimeoutError()])
        self.assert_failure("network")
        self.serve(DATA)
        with patch("trimui.releases.os.fsync", side_effect=OSError()):
            self.assert_failure("disk")
        self.open.side_effect = TimeoutError()
        self.assert_failure("network")
