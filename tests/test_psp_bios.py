import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from trimui import bios
from trimui.i18n import LANGUAGES
from trimui.inspect_text import tr


class PspBiosTests(unittest.TestCase):
    def setUp(self):
        card = TemporaryDirectory()
        self.addCleanup(card.cleanup)
        self.root = Path(card.name)
        self.emu = self.root / "Emus/PPSSPP"
        self.emu.mkdir(parents=True)
        (self.root / "Roms/PSP").mkdir(parents=True)
        (self.root / "RetroArch").mkdir()

    def configure(self, name, system="PSP"):
        config = {
            "label": "PPSSPP", "rompath": f"../../Roms/{system}", "extlist": "iso|cso",
            "launch": "launch_performance.sh",
            "launchlist": [{"name": name, "launch": "launch_performance.sh"},
                           {"name": "PPSSPP", "launch": "launch.sh"}],
        }
        (self.emu / "config.json").write_text(json.dumps(config), encoding="utf-8")

    def test_stock_launcher_for_selected_game_and_card(self):
        self.configure("PPSSPP Performance Mode")
        expected = bios.Check("PSP", "PPSSPP Performance Mode", "", "", "", "not_needed")
        self.assertEqual(bios.inspect(self.root, "PSP", Path("game.iso")), [expected])
        self.assertEqual(bios.inspect(self.root), [expected])

    def test_summary_in_all_languages(self):
        self.configure("PPSSPP")
        for lang in LANGUAGES:
            with self.subTest(lang=lang):
                message = bios.summary(self.root, "PSP", lang, Path("game.cso"))
                self.assertEqual(message, "BIOS · " + tr(lang, "not_needed"))
                self.assertNotEqual(message, "BIOS · " + tr(lang, "unmapped"))
                self.assertFalse(bios.needs_review(message, lang))

    def test_default_script_with_no_label(self):
        self.configure("")
        for command in ('./PPSSPPSDL "$1"', 'retroarch -L /cores/ppsspp_libretro.so "$1"'):
            with self.subTest(command=command):
                (self.emu / "launch_performance.sh").write_text(command, encoding="utf-8")
                self.assertEqual(bios.inspect(self.root, "PSP")[0].status, "not_needed")

    def test_unknown_default_or_different_system_remains_unmapped(self):
        for name, system in (("", "PSP"), ("PPSSPP Custom", "PSP"), ("PPSSPP", "PS")):
            with self.subTest(name=name, system=system):
                self.configure(name, system)
                self.assertEqual(bios.inspect(self.root, system)[0].status, "unmapped")
