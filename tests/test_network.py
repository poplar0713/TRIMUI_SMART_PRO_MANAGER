"""No remote servers needed for the launch and network check regressions."""
import os
import socket
import ssl
import unittest
from unittest.mock import patch
from urllib.error import HTTPError, URLError

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import main
from trimui import art_catalog, device, network, releases, identify


class BundleTests(unittest.TestCase):
    def test_offline_check_fails_if_ssl_policy_is_missing(self):
        with patch("sys.argv", ["manager", "--check-bundle"]), patch.object(
            ssl, "create_default_context", side_effect=FileNotFoundError()
        ), patch.object(main, "Manager") as window:
            self.assertEqual(main.run(), 2)
            window.assert_not_called()

    def test_live_check_uses_only_public_catalog_and_never_starts_manager(self):
        item = art_catalog.Candidate("box", "example.png")
        with (
            patch("sys.argv", ["manager", "--check-network"]),
            patch.object(main, "Manager") as window,
            patch.object(releases, "fetch_latest") as updates,
            patch.object(device, "latest_firmware") as firmware,
            patch.object(identify, "check_service") as dat,
            patch.object(art_catalog, "catalog", return_value={"sample": [item]}) as catalog,
            patch.object(art_catalog, "load") as preview,
        ):
            self.assertEqual(main.run(), 0)
            window.assert_not_called()
            updates.assert_called_once_with()
            firmware.assert_called_once_with()
            dat.assert_called_once_with()
            catalog.assert_called_once_with("ATARI2600", "box")
            preview.assert_called_once_with(None, None, item)

    def test_reports_independent_failures(self):
        with (
            patch.object(releases, "fetch_latest", side_effect=TimeoutError),
            patch.object(device, "latest_firmware", side_effect=OSError),
            patch.object(identify, "check_service", side_effect=ValueError),
            patch.object(art_catalog, "catalog", return_value={}) as catalog,
            patch.object(art_catalog, "load", side_effect=ValueError) as preview,
        ):
            self.assertEqual(network.check_services(), 1 | 2 | 4 | 16)
            preview.assert_not_called()
            catalog.return_value = {"sample": [art_catalog.Candidate("box", "a.png")]}
            self.assertEqual(network.check_services(), 1 | 2 | 8 | 16)


class MessageTests(unittest.TestCase):
    def test_wrapped_transport_errors(self):
        for reason, key in ((socket.gaierror(), "net_dns"), (TimeoutError(), "net_timeout"),
                            (ssl.SSLCertVerificationError(), "net_tls"), (OSError(), None)):
            with self.subTest(key=key):
                wrapped = releases.ReleaseError("network")
                wrapped.__cause__ = URLError(reason)
                self.assertEqual(network.failure_key(wrapped), key)

    def test_distinguish_request_limit_from_forbidden(self):
        for code, headers, expected in (
            (429, {}, "net_limit"), (403, {"X-RateLimit-Remaining": "0"}, "net_limit"),
            (403, {"Retry-After": "30"}, "net_limit"), (403, {}, None), (404, {}, None),
        ):
            with self.subTest(code=code, headers=headers):
                error = HTTPError("https://example.invalid", code, "unknown", headers, None)
                self.assertEqual(network.failure_key(error), expected)
