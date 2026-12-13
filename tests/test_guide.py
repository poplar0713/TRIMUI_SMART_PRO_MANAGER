"""Exercise the in-app reader with a synthetic PDF and isolated settings."""

import os
import unittest
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pypdfium2 as pdf
from PySide6.QtWidgets import QApplication

from trimui.guide import Guide


class GuideTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_no_document_then_choose_and_navigate(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "가이드.pdf"
            with closing(pdf.PdfDocument.new()) as document:
                document.new_page(480, 720).close()
                document.new_page(300, 200).close()
                document.save(path)
            with patch("trimui.guide.guide_paths", return_value=[]):
                guide = Guide("ko")
            self.assertTrue(guide.controls.isHidden())
            with patch("trimui.guide.QSettings") as settings, patch(
                "trimui.guide.QFileDialog.getOpenFileName", return_value=(str(path), "")
            ):
                guide.open_button.click()
                settings.return_value.setValue.assert_called_once_with("guide/path", str(path))
            with closing(guide.document):
                self.assertFalse(guide.controls.isHidden())
                self.assertEqual(guide.page.maximum(), 2)
                self.assertFalse(guide.previous.isEnabled())
                guide.next.click()
                self.assertEqual(guide.page.value(), 2)
                self.assertFalse(guide.next.isEnabled())
                guide.previous.click()
                guide.page_button.click()
                guide.larger.click()
                self.assertIsNone(guide.error)
                self.assertFalse(guide.canvas.pixmap().isNull())
                for lang in ("en", "ja", "es", "zh", "ko"):
                    guide.set_language(lang)
                    self.assertEqual(guide.page.value(), 1)
                invalid = Path(tmp) / "invalid.pdf"
                invalid.write_bytes(b"bad")
                self.assertFalse(guide.load(invalid))
                self.assertEqual(guide.path, path)
                guide.close()
