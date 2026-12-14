"""Synthetic DAT, core, firmware and cover fixtures. Never contact the network or a real card."""
import binascii
from hashlib import md5, sha1
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from zipfile import ZipFile

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import Qt
from PySide6.QtGui import QImage

from main import application
from tests.test_psp_metadata import _iso, EXPECTED
from tests.test_window import spin_until
from trimui import art_catalog as art, artwork, bios, identify, inspector, library, transfer
from trimui.i18n import LANGUAGES
from trimui.inspect_text import _TEXT


class InspectorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = application()

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.pc = Path(tmp.name)
        self.root = self.pc / "card"
        self.rom = self.root / "Roms/GB/042.gb"
        self.rom.parent.mkdir(parents=True)
        self.rom.write_bytes(b"original")
        self.dat = self.pc / "gb.dat"
        self.crc = f"{binascii.crc32(self.rom.read_bytes()):08x}"
        self.sha = sha1(self.rom.read_bytes()).hexdigest()
        self.dat.write_text(f'''clrmamepro (
  name "Game Boy"
)
game (
  name "Amber Peak (USA)"
  region "USA"
  rom ( name "Amber Peak (USA).gb" size 8 crc {self.crc.upper()} sha1 {self.sha.upper()} )
)
''', encoding="utf8")
        self.directory = self.root / "RetroArch/.retroarch/system"
        self.directory.mkdir(parents=True)
        self.core("GB", "Gambatte")
        self.enterContext(patch.object(identify, "index_file", return_value=self.pc / "titles.db"))
        self.enterContext(patch.object(art, "_cache_file", return_value=self.pc / "index.json"))

    def core(self, system, name):
        (self.root / "Roms" / system).mkdir(parents=True, exist_ok=True)
        folder = self.root / "Emus" / system
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "config.json").write_text(json.dumps({
            "launch": "launch.sh", "launchlist": [{"name": name, "launch": "launch.sh"}],
        }), encoding="utf8")

    def test_dat_zip_and_edit(self):
        self.assertIsNone(identify.identify(self.rom))
        self.assertEqual(identify.import_dat("GB", self.dat), 1)
        match = identify.identify(self.rom)
        self.assertEqual((match.title, match.region, match.system, match.strong),
                         ("Amber Peak (USA)", "USA", "GB", True))
        path = self.pc / "file.zip"
        with ZipFile(path, "w") as z:
            z.writestr("game.gb", b"original")
        self.assertEqual(match, identify.identify(path))
        with ZipFile(path, "a") as z:
            z.writestr("game2.gb", b"original")
        self.assertIsNone(identify.identify(path))
        self.rom.write_bytes(b"changed")
        self.assertIsNone(identify.identify(self.rom))
        self.assertEqual(identify.catalogues(), {"GB": 1})

    def test_identification_cache_is_independent_of_cancel_events(self):
        identify.import_dat("GB", self.dat)
        first = identify.identify(self.rom, cancel=Event())
        with patch.object(identify, "_hash", side_effect=AssertionError):
            self.assertEqual(identify.identify(self.rom, cancel=Event()), first)

    def test_alternate_dat_formats_and_collisions(self):
        self.dat.write_text(f'<datafile><machine name="Another (Japan)">'
                            f'<rom size="8" crc="{self.crc}"/></machine></datafile>', encoding="utf8")
        identify.import_dat("GBC", self.dat)
        result = identify.identify(self.rom)
        self.assertEqual(result.region, "Japan")
        self.assertFalse(result.strong)
        identify.import_dat("GB", self.dat)
        self.assertTrue(identify.identify(self.rom).ambiguous)
        self.assertEqual(identify.identify(self.rom, "gb").system, "GB")
        self.assertIsNone(identify.identify(self.rom, "PSP"))
        self.dat.write_text(f'<datafile><game name="Test"><rom size="8" crc="{self.crc}" '
                            f'sha1="{"a" * 40}"/></game></datafile>', encoding="utf8")
        identify.import_dat("GB", self.dat)
        self.assertEqual(identify.identify(self.rom).system, "GBC")

    def test_atomic_import_and_cancellation(self):
        with patch.object(art, "_fetch", return_value=self.dat.read_bytes()) as fetch:
            identify.import_dat("GB")
            url = fetch.call_args.args[0]
            self.assertTrue(url.endswith("/Nintendo%20-%20Game%20Boy.dat"))
            self.assertNotIn(self.rom.name, url)
        self.dat.write_bytes(b'<!DOCTYPE datafile [<!ENTITY X "x">]><datafile/>')
        with self.assertRaises(ValueError):
            identify.import_dat("GB", self.dat)
        self.assertEqual(identify.identify(self.rom).title, "Amber Peak (USA)")
        abort = Event()
        abort.set()
        self.assertIsNone(identify.identify(self.rom, cancel=abort))
        with self.assertRaises(InterruptedError):
            identify.import_dat("GB", self.dat, cancel=abort)
        self.assertEqual(identify.catalogues(), {"GB": 1})

    def test_bios_by_launcher_and_directory(self):
        self.core("FC", "FCEUmm")
        self.core("NDS", "DraStic")
        self.assertEqual(bios.inspect(self.root, "NDS")[0].status, "unmapped")
        self.assertIn("FDS", bios.summary(self.root, "FC", "en", Path("disk.fds")))
        self.assertEqual(bios.summary(self.root, "FC", "en", Path("game.nes")), "")
        row = bios.inspect(self.root, "GB")[0]
        self.assertFalse(row.required)
        self.assertEqual(row.status, "missing")
        target = self.root / "Extras/firmware/gb_bios.bin"
        target.parent.mkdir(parents=True)
        target.write_bytes(b"fixture")
        cfg = self.root / "RetroArch/retroarch.cfg"
        cfg.write_text('system_directory = "/mnt/SDCARD/Extras/firmware"')
        self.assertEqual(bios.inspect(self.root, "GB")[0].status, "mismatch")
        digest = md5(target.read_bytes()).hexdigest()
        with patch.dict(bios._PROFILES, {("gambatte", "GB"): [("gb_bios.bin", digest)]}):
            self.assertEqual(bios.inspect(self.root, "GB")[0].status, "ok")
            cfg.write_text('system_directory = "/mnt/SDCARD/../Extras"')
            self.assertEqual(bios.inspect(self.root, "GB")[0].status, "unknown")
        self.assertEqual(target.read_bytes(), b"fixture")

    def test_remote_retries_and_no_rate_limit_retry(self):
        with patch.object(art, "_fetch_once", side_effect=[TimeoutError, b"ok"]), patch.object(art.time, "sleep"):
            self.assertEqual(art._fetch("https://example.invalid", 2), b"ok")
        error = HTTPError("https://example.invalid", 429, "", {}, None)
        with patch.object(art, "_fetch_once", side_effect=error) as fetch:
            with self.assertRaises(HTTPError):
                art._fetch("https://example.invalid", 2)
            self.assertEqual(fetch.call_count, 1)

    def test_required_bios_advisory_all_languages(self):
        self.core("FC", "FCEUmm")
        self.core("NDS", "DraStic")
        disk = self.directory / "disksys.rom"
        cart = self.pc / "cart.zip"
        with ZipFile(cart, "w") as z:
            z.writestr("cartridge.nes", b"fixture")
        self.assertFalse(bios.needs_review(bios.summary(self.root, "FC", "en", cart), "en"))
        for lang in LANGUAGES:
            self.assertTrue(bios.needs_review(bios.summary(self.root, "FC", lang, Path("disk.fds")), lang))
            self.assertFalse(bios.needs_review(bios.summary(self.root, "FC", lang, Path("cart.nes")), lang))
            self.assertFalse(bios.needs_review(bios.summary(self.root, "GB", lang), lang))
            self.assertFalse(bios.needs_review(bios.summary(self.root, "NDS", lang), lang))
        disk.write_bytes(b"fixture")
        self.assertTrue(bios.needs_review(bios.summary(self.root, "FC", "en"), "en"))
        with patch.dict(bios._PROFILES, {("fceumm", "FC"): [
                ("disksys.rom", md5(disk.read_bytes()).hexdigest(), True, "FDS")]}):
            self.assertFalse(bios.needs_review(bios.summary(self.root, "FC", "en"), "en"))

    def test_persistent_cache_and_checksums(self):
        identify.import_dat("GB", self.dat)
        trees = [[{"sha": "a" * 40, "type": "tree", "path": "Named_Boxarts"}],
                 [{"type": "blob", "size": 12, "sha": "b" * 40, "path": "Amber Peak (USA).png"}]]
        with patch.object(art, "_tree", side_effect=trees) as api:
            for _ in range(2):
                found, certain, failed = art.find_all(
                    self.root, transfer.card_token(self.root), library.scan(self.root),
                    "box", Event(), lambda *a: None)
                self.assertFalse(failed)
                self.assertEqual(found["Roms/GB/042.gb"][0].name, "Amber Peak (USA).png")
                self.assertIn("Roms/GB/042.gb", certain)
            self.assertEqual(api.call_count, 2)

    def test_multiple_systems_and_weak_matches(self):
        self.core("GBA", "mGBA")
        self.rom.rename(self.rom.with_name("Amber Peakk.gb"))
        (self.root / "Roms/GBA/City.gba").write_bytes(b"a")
        candidates = {"amberpeak": [art.Candidate("box", "Amber Peak.png", art.REPOS["GB"], "c" * 40)]}
        with patch.object(art, "catalog", side_effect=[candidates, TimeoutError]) as api, patch.object(
                art, "load", return_value=(QImage(12, 12, QImage.Format_RGB32), b"preview")):
            dlg = artwork.ArtworkDialog(self.root, library.scan(self.root), "en")
            self.addCleanup(dlg.close)
            dlg.setAttribute(Qt.WA_DontShowOnScreen)
            dlg.show()
            spin_until(dlg.panel.isEnabled)
            dlg.lookup.click()
            spin_until(lambda: dlg.panel.isEnabled() and dlg.hashes)
            self.assertEqual(api.call_count, 2)
            self.assertIn("GBA", dlg.status.text())
            dlg.mark.click()
            self.assertFalse(dlg.checked)
            self.assertIn("Review", dlg.listing.item(0).text())
            dlg.listing.item(0).setCheckState(Qt.Checked)
            self.assertTrue(dlg.checked)
            dlg.reject()

    def test_all_languages_dialog_offline(self):
        identify.import_dat("GB", self.dat)
        self.assertTrue(all(len(row) == len(LANGUAGES) and all(row) for row in _TEXT.values()))
        with patch.object(art, "_fetch") as fetch:
            for lang in LANGUAGES:
                self.assertTrue(inspector.HELP[lang])
                dlg = inspector.InspectorDialog(self.root, lang, system="GB", path=self.rom)
                dlg.setAttribute(Qt.WA_DontShowOnScreen)
                dlg.show()
                spin_until(lambda: not dlg.busy)
                self.assertIn("Amber Peak", dlg.result.text())
                dlg.bios_tab.click()
                spin_until(lambda: not dlg.busy)
                self.assertIn("gb_bios.bin", dlg.details.text())
                dlg.reject()
            fetch.assert_not_called()

    def inspector(self, **options):
        dlg = inspector.InspectorDialog(self.root, "ko", **options)
        self.addCleanup(dlg.reject)
        dlg.setAttribute(Qt.WA_DontShowOnScreen)
        dlg.show()
        spin_until(lambda: not dlg.busy)
        return dlg

    def test_selected_psp_without_catalogue_is_immediate_and_scoped(self):
        self.core("PSP", "PPSSPP Performance Mode")
        rom = self.root / "Roms/PSP/unrelated.iso"
        rom.write_bytes(_iso())
        with patch.object(identify, "fingerprint") as hashing, patch.object(art, "_fetch") as fetch:
            dlg = self.inspector(system="PSP", path=rom)
            self.assertIn(EXPECTED.title, dlg.result.text())
            self.assertIn(EXPECTED.disc_id, dlg.result.text())
            self.assertIn("UMD 1/2", dlg.result.text())
            self.assertIn(dlg.tr_id("no_catalogue"), dlg.result.text())
            self.assertIn(dlg.tr_id("not_needed"), dlg.result.text())
            dlg.bios_tab.click()
            spin_until(lambda: not dlg.busy)
            self.assertEqual(dlg.listing.count(), 1)
            self.assertIn("PPSSPP Performance Mode", dlg.listing.item(0).text())
            self.assertEqual(dlg.details.text(), dlg.tr_id("not_needed"))
            self.assertTrue(dlg.faq.isVisible())
            hashing.assert_not_called()
            fetch.assert_not_called()

    def test_choose_psp_in_tools_and_compare_separately(self):
        self.core("PSP", "PPSSPP")
        rom = self.pc / "unknown.ISO"
        rom.write_bytes(_iso())
        identify.import_dat("PSP", self.dat)
        dlg = self.inspector()
        dlg.bios_tab.click()
        spin_until(lambda: not dlg.busy)
        self.assertGreaterEqual(dlg.listing.count(), 2)
        dlg.games_tab.click()
        with patch.object(inspector.QFileDialog, "getOpenFileName", return_value=(str(rom), "")), \
                patch.object(identify, "fingerprint") as hashing:
            dlg.choose.click()
            spin_until(lambda: not dlg.busy)
            hashing.assert_not_called()
        self.assertEqual(dlg.system.currentData(), "PSP")
        self.assertIn(dlg.tr_id("pending"), dlg.result.text())
        dlg.checksum.click()
        spin_until(lambda: not dlg.busy)
        self.assertIn(EXPECTED.title, dlg.result.text())
        self.assertIn(dlg.tr_id("nomatch"), dlg.result.text())
        self.assertIn(sha1(rom.read_bytes()).hexdigest(), dlg.result.text())
        dlg.system.setCurrentText("GB")
        spin_until(lambda: not dlg.busy)
        self.assertNotIn(EXPECTED.disc_id, dlg.result.text())
        self.assertIn("gb_bios.bin", dlg.result.text())
        dlg.bios_tab.click()
        spin_until(lambda: not dlg.busy)
        self.assertIn("gb_bios.bin", dlg.details.text())
        self.assertFalse(dlg.faq.isVisible())

    def test_psp_metadata_survives_broken_index_and_is_escaped(self):
        self.core("PSP", "PPSSPP")
        identify.index_file().write_bytes(b"broken index")
        rom = self.pc / "unrelated.iso"
        rom.write_bytes(_iso(TITLE="<img src='x'>"))
        dlg = self.inspector(system="PSP", path=rom)
        self.assertNotIn("<img", dlg.result.text())
        self.assertIn("&lt;img", dlg.result.text())
        self.assertIn(EXPECTED.disc_id, dlg.result.text())
        self.assertIn(dlg.tr_id("invalid"), dlg.result.text())
        self.assertIn(dlg.tr_id("not_needed"), dlg.result.text())

    def test_psp_catalogue_match_is_separate_from_embedded_title(self):
        rom = self.pc / "game.iso"
        raw = _iso()
        rom.write_bytes(raw)
        self.dat.write_text(f'<datafile><game name="Catalogue title">'
                            f'<rom size="{len(raw)}" sha1="{sha1(raw).hexdigest()}"/>'
                            '</game></datafile>', encoding="utf8")
        identify.import_dat("PSP", self.dat)
        dlg = self.inspector(system="PSP", path=rom)
        self.assertIn(EXPECTED.title, dlg.result.text())
        self.assertNotIn("Catalogue title", dlg.result.text())
        dlg.checksum.click()
        spin_until(lambda: not dlg.busy)
        self.assertIn("Catalogue title", dlg.result.text())
        self.assertIn(EXPECTED.title, dlg.result.text())
        self.assertNotIn(dlg.tr_id("pending"), dlg.result.text())

    def test_unreadable_psp_metadata_does_not_imply_a_match(self):
        self.core("PSP", "PPSSPP")
        rom = self.pc / "unknown.iso"
        rom.write_bytes(b"not an ISO")
        dlg = self.inspector(system="PSP", path=rom)
        self.assertIn(dlg.tr_id("no_metadata"), dlg.result.text())
        self.assertNotIn(dlg.tr_id("nomatch"), dlg.result.text())
        dlg.checksum.click()
        spin_until(lambda: not dlg.busy)
        self.assertIn(sha1(rom.read_bytes()).hexdigest(), dlg.result.text())
        self.assertIn(dlg.tr_id("no_catalogue"), dlg.result.text())

    def test_cartridge_skips_disk_only_bios_without_card_error(self):
        self.core("FC", "FCEUmm")
        rom = self.pc / "game.nes"
        rom.write_bytes(b"cartridge")
        dlg = self.inspector(system="FC", path=rom)
        dlg.bios_tab.click()
        spin_until(lambda: not dlg.busy)
        self.assertEqual(dlg.listing.count(), 0)
        self.assertEqual(dlg.details.text(), dlg.tr_id("no_checks"))
        self.assertFalse(dlg.status.text())
