"""Launcher metadata from disposable card layouts only."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from trimui.emulators import Emulator, read_emulators
from trimui.library import systems


class EmulatorTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.card = Path(temp.name)
        for folder in ("Emus", "Roms", "Imgs"):
            (self.card / folder).mkdir()

    def config(self, folder, **values):
        path = self.card / "Emus" / folder
        path.mkdir(exist_ok=True)
        (path / "config.json").write_text(json.dumps(values), encoding="utf-8-sig")
        return path / "launch.sh"

    def test_matches_rom_folder_and_preserves_validated_extensions(self):
        for code in ("WS", "PSP", "GBA"):
            (self.card / "Roms" / code).mkdir()
        path = self.config("WSC", label="WonderSwan Color", rompath="../../Roms/ws",
                           launch="./launch.sh", extlist="wsc|ws|zip|exe")
        path.write_text('exec retroarch -L "/cores/mednafen_wswan_libretro.so" "$1"')
        self.config("PPSSPP", label="PPSSPP", rompath="/mnt/SDCARD/Roms/PSP/",
                    launch="perf.sh", launchlist=[
                        {"name": "PPSSPP", "launch": "launch.sh"},
                        {"name": "PPSSPP Performance Mode", "launch": "perf.sh"},
                        {"name": "PPSSPP", "launch": "alt.sh"},
                    ])
        results = read_emulators(self.card, systems(self.card))
        self.assertEqual(set(results), {"WS", "PSP", "GBA"})
        self.assertEqual(results["WS"], Emulator("WS", "WSC", "WonderSwan Color",
                                                 "Mednafen WonderSwan", (), ("wsc", "ws", "zip")))
        self.assertEqual(results["PSP"].engine, "PPSSPP Performance Mode")
        self.assertEqual(results["PSP"].alternatives, ("PPSSPP",))
        self.assertEqual(results["GBA"].engine, "")
        self.assertIn("gba", results["GBA"].extensions)

    def test_default_is_not_the_first_option_or_a_commented_command(self):
        path = self.config("GBA", launch="launch.sh", launchlist=[
            {"name": "gPSP", "launch": "gpsp.sh"}, None, {"name": [], "launch": 23}])
        path.write_text('#retroarch -L gpsp_libretro.so\n'
                        'echo retroarch -L gpsp_libretro.so\n'
                        'HOME=$RA/ $RA/ra64.trimui -v -L $RA/cores/mgba_libretro.so "$*"')
        emu = read_emulators(self.card, {"GBA": ("gba",)})["GBA"]
        self.assertEqual((emu.engine, emu.alternatives), ("mGBA", ("gPSP",)))
        path.write_text("retroarch -L core1_libretro.so\nretroarch -L core2_libretro.so")
        self.assertFalse(read_emulators(self.card, {"GBA": ()})["GBA"].engine)

    def test_standalone_and_collection(self):
        self.config("NDS", launch="launch.sh").write_text('echo PPSSPP\n./drastic "$*"')
        self.config("BEST", launch="launch.sh").write_text("./drastic")
        meta = read_emulators(self.card, {"NDS": ("nds",), "BEST": ()})
        self.assertEqual(meta["NDS"].engine, "DraStic")
        self.assertEqual(meta["BEST"], Emulator("BEST"))

    def test_unknown_or_malformed_config_is_optional(self):
        (self.config("CUSTOM").parent / "config.json").write_text("{")
        self.config("PS", label="bad\nlabel", launch=[], launchlist={})
        meta = read_emulators(self.card, {"CUSTOM": ("zip",), "PS": ("chd",)})
        self.assertEqual(meta["CUSTOM"], Emulator("CUSTOM", extensions=("zip",)))
        self.assertEqual(meta["PS"].label, "")
        self.assertEqual(meta["PS"].engine, "")

    def test_only_small_regular_scripts_in_the_emulator_folder_are_read(self):
        for unsafe in ("../launch.sh", "/tmp/launch.sh", "NUL.sh", "X:launch.sh", "x.sh; echo x"):
            self.config("NDS", launch=unsafe)
            with patch("trimui.emulators._script_engine") as read:
                self.assertFalse(read_emulators(self.card, {"NDS": ()})["NDS"].engine)
                read.assert_not_called()
        script = self.config("NDS", launch="launch.sh")
        script.write_text("./drastic\n" + " " * (64 * 1024))
        self.assertFalse(read_emulators(self.card, {"NDS": ()})["NDS"].engine)
        script.write_text("./drastic\n")
        inode = script.lstat().st_ino
        with patch("trimui.emulators._link", side_effect=lambda info: info.st_ino == inode):
            self.assertFalse(read_emulators(self.card, {"NDS": ()})["NDS"].engine)
