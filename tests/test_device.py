"""TG5040 firmware and UI checks, without a card or network."""
import io
import json
import os
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication

from trimui import device
from trimui.device_text import TEXT
from trimui.i18n import LANGUAGES


class DeviceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_all_languages_require_model_confirmation(self):
        for row in TEXT.values():
            self.assertEqual(len(row), len(LANGUAGES))
            self.assertTrue(all(row))
        for lang in LANGUAGES:
            dialog = device.DeviceDialog(None, lang)
            self.addCleanup(dialog.close)
            self.assertFalse(dialog.check.isEnabled())
            self.assertFalse(dialog.download.isEnabled())
            dialog.model.setChecked(True)
            self.assertTrue(dialog.check.isEnabled())
            self.assertTrue(dialog.download.isEnabled())
            dialog.version.setText("TG5040")
            self.assertFalse(dialog.check.isEnabled())
            dialog.version.setText("1.0.4")
            self.assertEqual(dialog.guide.text(), dialog.t("old_refresh"))
            dialog._checked("1.1.1", None)
            self.assertEqual(dialog.status.text(), dialog.t("new_version", version="1.1.1"))
            dialog.version.setText("1.1.1")
            self.assertEqual(dialog.guide.text(), dialog.t("new_refresh"))
            self.assertEqual(dialog.status.text(), dialog.t("same_version", version="1.1.1"))
            dialog.model.setChecked(False)
            self.assertFalse(dialog.download.isEnabled())

    def test_compare_numeric(self):
        self.assertEqual(device.compare_firmware("", "1.1.1"), "version_only")
        self.assertEqual(device.compare_firmware("v1.1.1", "1.1.1"), "same_version")
        self.assertEqual(device.compare_firmware("1.10.1", "1.2.1"), "ahead")
        self.assertEqual(device.compare_firmware("1.0.4", "1.2.1"), "new_version")
        with self.assertRaises(ValueError):
            device.compare_firmware("1.0.4-beta", "1.1.1")

    @patch("trimui.device.build_opener")
    def test_only_official_stable_release(self, opener):
        def check(**values):
            metadata = {"tag_name": "v1.1.1", "html_url": f"{device.RELEASES_PAGE}/tag/v1.1.1",
                        "draft": False, "prerelease": False}
            response = io.BytesIO(json.dumps(metadata | values).encode())
            response.status = 200
            opener.return_value.open.return_value = response
            return device.latest_firmware()

        self.assertEqual(check(), "1.1.1")
        for bad in ({"tag_name": "bad"}, {"prerelease": True}, {"draft": True},
                    {"html_url": "https://example.invalid"}, {"name": "x" * 300000}):
            with self.assertRaises(ValueError):
                check(**bad)
