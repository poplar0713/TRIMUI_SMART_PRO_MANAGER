"""No device or internet access. Exercise actual card transfers into a temp directory."""
import hashlib
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QImage
from PySide6.QtWidgets import QApplication

from main import application
from trimui import art_catalog as art, library, transfer
from trimui.art_text import TEXT
from trimui.artwork import ArtworkDialog
from trimui.i18n import LANGUAGES
from tests.test_window import spin_until


class ArtworkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = application()

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.pc = Path(tmp.name)
        self.root = self.pc / "card"
        self.rom = self.root / "Roms/GB/Fun/Sun Rise (USA).gb"
        self.rom.parent.mkdir(parents=True)
        self.rom.write_bytes(b"game")
        self.dest = self.root / "Imgs/LCD/Fun/Sun Rise (USA).png"
        self.source = self.root / "Imgs/LCD/Sun-Rise.png"
        self.source.parent.mkdir(parents=True)
        config = self.root / "Emus/GB/config.json"
        config.parent.mkdir(parents=True)
        config.write_text('{"imgpath":"../../Imgs/LCD"}')
        self.picture(self.source)
        self.games = library.scan(self.root)
        self.rom_id = self.games[0].rom
        self.token, self.found = art.local_matches(self.root, self.games)
        self.source_ref = self.found[self.rom_id]

    def picture(self, file):
        pic = QImage(900, 400, QImage.Format_RGB32)
        pic.fill(Qt.red)
        self.assertTrue(pic.save(str(file), "PNG"))

    def save(self, source=None, digest=None):
        return art.apply(self.root, self.token, {self.rom_id: (source or self.source_ref, digest)},
                         Event(), lambda *args: None)

    def test_card_copy_uses_config_and_preserves_originals(self):
        before = self.source.read_bytes()
        self.assertFalse(self.dest.exists())
        self.assertEqual(self.save(), {self.rom_id})
        self.assertEqual(self.source.read_bytes(), before)
        self.assertEqual(self.rom.read_bytes(), b"game")
        self.assertEqual(QImage(str(self.dest)).width(), 540)
        self.assertEqual(library.scan(self.root)[0].cover, self.dest.relative_to(self.root).as_posix())
        self.dest.write_bytes(b"already there")
        self.assertFalse(self.save())
        self.assertEqual(self.dest.read_bytes(), b"already there")

    def test_ambiguous_and_already_attached_skipped(self):
        second = self.source.with_name("SunRise [J].png")
        self.picture(second)
        self.assertFalse(art.local_matches(self.root, self.games)[1])
        self.rom.with_name("Sun-Rise.gb").write_bytes(b"game")
        self.rom.with_name("SunRise [J].gb").write_bytes(b"game")
        self.assertFalse(art.local_matches(self.root, library.scan(self.root))[1])

    def test_best_and_pc_image(self):
        best = self.root / "Best/Handheld/Roms/Evening.gb"
        best.parent.mkdir(parents=True)
        best.write_bytes(b"game")
        source = self.pc / "Image.png"
        self.picture(source)
        self.rom_id = best.relative_to(self.root).as_posix()
        self.assertTrue(self.save(art.Candidate("pc", str(source))))
        self.assertTrue(best.with_suffix(".png").is_file())

    def test_skip_invalid_stale_missing_and_changed_card(self):
        self.assertFalse(self.save(digest=b"outdated"))
        self.source.write_bytes(b"not an image")
        self.assertFalse(self.save())
        self.assertFalse(self.dest.exists())
        self.picture(self.source)
        self.rom.unlink()
        self.assertFalse(self.save())
        self.token = ("stale",)
        with self.assertRaises(transfer.TransferError):
            self.save()
        self.assertFalse(self.dest.exists())

    def test_catalog_uses_safe_matching_and_pinned_content(self):
        data = self.source.read_bytes()
        sha = hashlib.sha1(f"blob {len(data)}\0".encode() + data, usedforsecurity=False).hexdigest()
        root = [{"path": "Named_Boxarts", "sha": "1" * 40, "type": "tree"}]
        rows = [{"type": "blob", "size": len(data), "sha": sha, "path": name} for name in
                ("Sun-Rise (Europe).png", "Sun-Rise (USA).png", "../escape.png")]
        with patch.object(art, "_tree", side_effect=[root, rows]):
            groups = art.catalog("GB", "box")
        self.assertEqual(list(groups), ["sunrise"])
        top = art.alternatives(groups, self.rom_id)[0]
        self.assertEqual(top.name, "Sun-Rise (USA).png")
        with patch.object(art, "_fetch", return_value=b"other"):
            with self.assertRaises(ValueError):
                art.load(self.root, self.token, top)
        with patch.object(art, "_fetch", return_value=data) as fetch:
            self.assertTrue(self.save(top))
            self.assertTrue(fetch.call_args.args[0].endswith("/Named_Boxarts/Sun-Rise%20%28USA%29.png"))

    def test_multiple_selected_and_cancelled(self):
        second = self.rom.with_name("Noon.gb")
        second.write_bytes(b"game2")
        picks = {name: (self.source_ref, None) for name in
                 (self.rom_id, second.relative_to(self.root).as_posix())}
        cancel = Event()
        args = self.root, self.token, picks, cancel
        self.assertFalse(art.apply(*args, lambda *p: cancel.set()))
        self.assertFalse(self.dest.exists())
        cancel.clear()
        self.assertEqual(art.apply(*args, lambda *p: None), set(picks))
        self.assertEqual(len([g for g in library.scan(self.root) if g.cover]), 2)

    def test_remote_choice_keeps_already_checked_local_match(self):
        widget = self.dialog("en")
        widget.mark.click()
        extra = art.Candidate("logo", "Sunrise.png", art.REPOS["GB"], "a" * 40)
        widget.kind.setCurrentIndex(widget.kind.findData("logo"))
        with patch.object(art, "catalog", return_value={"sunrise": [extra]}):
            widget.lookup.click()
            spin_until(lambda: widget.panel.isEnabled())
        self.assertEqual(widget.choice.currentData(), self.source_ref)
        self.assertEqual(widget.choice.count(), 2)
        widget.choice.setCurrentIndex(1)
        self.assertEqual(widget.choice.currentData(), extra)
        widget.reject()
        self.assertFalse(self.dest.exists())

    def dialog(self, lang):
        widget = ArtworkDialog(self.root, self.games, lang, game=self.games[0])
        widget.setAttribute(Qt.WA_DontShowOnScreen)
        widget.show()
        self.addCleanup(widget.close)
        spin_until(lambda: widget.panel.isEnabled() and widget.hashes)
        return widget

    def test_dialog_visible_selection_and_confirmed_save(self):
        self.assertTrue(all(len(row) == len(LANGUAGES) and all(row) for row in TEXT.values()))
        with patch.object(art, "_fetch") as fetch:
            for lang in LANGUAGES:
                widget = self.dialog(lang)
                self.assertTrue(widget.lookup.isEnabled())
                self.assertFalse(widget.save.isEnabled())
                widget.mark.click()
                self.assertTrue(widget.save.isEnabled())
                widget.search.setText("no match")
                self.assertFalse(widget.save.isEnabled())
                self.assertFalse(self.dest.exists())
                if lang != next(reversed(LANGUAGES)):
                    widget.reject()
            fetch.assert_not_called()
        widget.search.clear()
        widget.mark.click()
        QTimer.singleShot(0, lambda: QApplication.activeModalWidget().accept())
        widget.save.click()
        spin_until(lambda: not widget.saving)
        self.assertTrue(widget.changed)
        self.assertTrue(self.dest.is_file())
        self.assertEqual(widget.listing.count(), 0)
