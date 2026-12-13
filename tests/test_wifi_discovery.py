"""Offline Wi-Fi discovery, host continuity and telemetry. Never uses a LAN."""
from io import BytesIO
import os
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QApplication
from zeroconf import ServiceStateChange

from trimui import wifi_discovery as discovery, wifi_monitor as monitor
from trimui.wifi import WifiDialog
from trimui.wifi_text import TEXT, LANGUAGES
from trimui.wifi_help import HELP


KIND = "_trimui._tcp.local."
NAME = "My handheld." + KIND
PIN = "ssh-ed25519\nSHA256:" + "A" * 43


class DiscoveryTests(unittest.TestCase):
    @patch("zeroconf.Zeroconf")
    @patch("zeroconf.ServiceBrowser")
    def test_only_announced_handhelds_without_tcp(self, browser, zc):
        network = zc.return_value.__enter__.return_value
        record = network.get_service_info.return_value
        record.port = 22
        record.parsed_addresses.return_value = [
            "192.168.1.8", "192.168.1.8", "8.8.8.8", "127.0.0.1", "fe80::1", "example.org"]

        def advertise(client, _types, handlers):
            for kind, name in ((KIND, NAME), ("_ssh._tcp.local.", "Printer._ssh._tcp.local.")):
                handlers[0](zeroconf=client, service_type=kind, name=name,
                            state_change=ServiceStateChange.Added)
            return Mock()
        browser.side_effect = advertise
        with patch("socket.create_connection") as connect:
            found = discovery.discover(seconds=.08)
            connect.assert_not_called()
        self.assertEqual(network.get_service_info.call_count, 1)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].endpoint, "192.168.1.8:22")
        self.assertNotIn("handheld", found[0].service)

    def test_untrusted_broadcasts_and_ambiguous_changes(self):
        for kind, name, port in ((KIND, NAME, 0), (KIND, NAME, 65536), (KIND, NAME, "22"),
                                 (KIND, "\n" + NAME, 22), ("_http._tcp.local.", NAME, 22)):
            self.assertEqual(discovery._advertised(kind, name, port, ["10.1.1.8"]), [])
        a, b, c = discovery._advertised("_ssh._tcp.local.", "TG5040._ssh._tcp.local.", 22,
                                        ["10.1.1.8", "10.1.1.9", "10.1.1.10"])
        saved = discovery.Pairing(a, PIN)
        self.assertEqual(discovery.reconnect_target(saved, [b]), b)
        self.assertEqual(discovery.reconnect_target(saved, [b, c]), a)
        self.assertEqual(discovery.reconnect_target(saved, []), a)
        self.assertTrue(saved.recognizes(b))
        self.assertFalse(saved.recognizes(discovery.Handheld(c.address, c.port)))


class MonitorTests(unittest.TestCase):
    @staticmethod
    def peer(files):
        peer = Mock()
        def read(path, mode):
            if mode != "rb" or ".." in path:
                raise AssertionError(path)
            if path not in files:
                raise FileNotFoundError
            return BytesIO(files[path])
        peer.open.side_effect = read
        peer.listdir.return_value = ["../bad", "usb", "axp2202-battery"]
        peer._request.side_effect = OSError("statvfs unsupported")
        return peer

    def test_read_only_measurements(self):
        peer = self.peer({"/sys/class/power_supply/axp2202-battery/capacity": b"0\n",
                          "/sys/class/power_supply/axp2202-battery/status": b"Charging\n",
                          "/sys/class/thermal/thermal_zone0/temp": b"46250\n",
                          "/proc/stat": b"cpu 75 0 25 100 0 0 0 0 2 4\ncpu0 4 3 2 1",
                          "/proc/meminfo": b"MemTotal: 4096 kB\nMemAvailable: 1024 kB\n",
                          "/etc/version": b"1.1.1\n"})
        peer._request.side_effect = None
        response = Mock()
        response.get_remainder.return_value = struct.pack(">11Q", 4096, 1024, 8192, 4096, 2048, *[0]*6)
        peer._request.return_value = 201, response
        result = monitor.sample(peer, (100, 80))
        self.assertEqual(result, monitor.Sample(0, "charging", (200, 100), 80,
                                                (3 * 2**20, 4 * 2**20), 46.25, "1.1.1",
                                                (2 * 2**20, 8 * 2**20)))
        peer._request.assert_called_once_with(200, "statvfs@openssh.com", "/mnt/SDCARD")
        peer.exec_command.assert_not_called()

    def test_unsupported_and_malformed_values_are_not_guessed(self):
        peer = self.peer({"/sys/class/power_supply/axp2202-battery/capacity": b"101",
                          "/sys/class/thermal/thermal_zone0/temp": b"-999999",
                          "/proc/stat": b"cpu 9 4 1 -5",
                          "/proc/meminfo": b"MemTotal: 1 kB\nMemAvailable: 9 kB",
                          "/etc/version": b"<b>oops</b>"})
        self.assertEqual(monitor.sample(peer), monitor.Sample(*[None]*8))
        self.assertEqual(monitor.sample(self.peer({})), monitor.Sample(*[None]*8))
        self.assertEqual(monitor._cpu("cpu 2 2 2 2", (10, 5)), ((8, 2), None))
        self.assertEqual(monitor._memory("MemTotal: 9 kB\nMemFree: 4 kB"), (5120, 9216))


class DialogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        folder = Path(self.enterContext(TemporaryDirectory()))
        self.settings = QSettings(str(folder / "test.ini"), QSettings.IniFormat)
        self.old, self.new = discovery._advertised(KIND, NAME, 22, ["10.0.0.2", "10.0.0.6"])
        self.submit = self.enterContext(patch("trimui.wifi.submit"))

    def dialog(self):
        dialog = WifiDialog("en", settings=self.settings)
        self.addCleanup(dialog.close)
        return dialog

    def test_only_remember_after_login_with_consent(self):
        dialog = self.dialog()
        dialog._discovered(False, [self.old], None)
        dialog.remember.setChecked(True)
        dialog._negotiate()
        dialog._negotiated((Mock(), PIN), None)
        dialog.user.setText("user_xyz")
        dialog.password.setText("secret_xyz")
        dialog.trusted.setChecked(True)
        dialog._login()
        self.assertIsNone(discovery.load_pairing(self.settings))
        dialog._logged_in((Mock(), []), None)
        self.assertEqual(discovery.load_pairing(self.settings), discovery.Pairing(self.old, PIN))
        self.settings.sync()
        self.assertNotIn(b"_xyz", Path(self.settings.fileName()).read_bytes())
        dialog._reset()
        dialog.forget.click()
        self.assertIsNone(discovery.load_pairing(self.settings))

    def test_changed_address_must_still_match_host_key(self):
        discovery.store_pairing(self.settings, discovery.Pairing(self.old, PIN))
        dialog = self.dialog()
        dialog._discovered(True, [self.new], None)
        self.assertEqual(dialog.target, self.new)
        self.assertEqual(dialog.address.text(), self.new.address)
        transport = Mock()
        dialog._negotiated((transport, PIN[:-1] + "B"), None)
        transport.close.assert_called_once()
        self.assertEqual(dialog.pages.currentIndex(), 0)
        self.assertIn("blocked", dialog.status.text())
        self.assertIsNone(dialog.transport)
        self.assertEqual(discovery.load_pairing(self.settings).device, self.old)
        dialog._negotiate()
        dialog._negotiated((Mock(), PIN), None)
        self.assertEqual(dialog.pages.currentIndex(), 1)
        self.assertFalse(dialog.submit.isEnabled())
        self.assertFalse(dialog.trusted.isChecked())
        self.assertFalse(dialog.password.text())

    def test_status_sampling_stops_and_ignores_late_completion(self):
        dialog = self.dialog()
        dialog._discovered(False, [self.old], None)
        dialog._negotiate()
        dialog._negotiated((Mock(), PIN), None)
        dialog._logged_in((Mock(), []), None)
        self.assertIsNone(discovery.load_pairing(self.settings))
        dialog.switch.click()
        callback = self.submit.call_args.args[1]
        self.assertFalse(dialog.switch.isEnabled())
        callback(monitor.Sample(51, "on_battery", (400, 60), 73, None, None, None, None), None)
        self.assertIn("51%", dialog.metrics["battery"].text())
        self.assertEqual(dialog.metrics["cpu"].text(), "73%")
        self.assertEqual(dialog.metrics["card_free"].text(), "—")
        self.assertTrue(dialog._timer.isActive())
        dialog.switch.click()
        self.assertFalse(dialog._timer.isActive())
        dialog.switch.click()
        dialog._reset()
        self.submit.call_args.args[1](None, OSError())
        self.assertFalse(dialog._timer.isActive())
        self.assertFalse(dialog.status.text())

    def test_translations_and_guide_cover_all_languages(self):
        self.assertEqual(set(HELP), set(LANGUAGES))
        for key, labels in TEXT.items():
            self.assertEqual(len(labels), len(LANGUAGES), key)
            self.assertTrue(all(s.strip() for s in labels), key)
