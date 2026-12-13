import json
import tempfile
import unittest
from pathlib import Path

from trimui.library import art_dir, companions, is_card, scan, systems


class LibraryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for folder in ("Roms", "Emus", "Imgs"):
            (self.root / folder).mkdir()

    def put(self, name, content=b"x"):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        return path

    def config(self, folder, **values):
        self.put(folder + "/config.json", json.dumps(values).encode())

    def test_card_layout(self):
        self.assertTrue(is_card(self.root))
        (self.root / "Imgs").rmdir()
        self.assertFalse(is_card(self.root))
        (self.root / "RetroArch").mkdir()
        self.assertTrue(is_card(self.root))
        (self.root / "Emus").rmdir()
        self.assertFalse(is_card(self.root))
        with self.assertRaises(FileNotFoundError):
            scan(self.root)

    def test_config_and_empty_rom_folder(self):
        self.config("Emus/WSC", rompath="../../Roms/WS", extlist="wsc|ws|zip|exe")
        self.config("Emus/PGM", imgpath="../../Imgs/FBNEO", extlist="zip")
        self.put("Roms/GBA/GBA_cache7.db")
        self.put("Imgs/GBA/old.png")
        self.put("Roms/WS/Wonder.WSC")
        self.put("Roms/WS/Wonder.exe")
        self.put("Roms/PGM/test.zip")
        self.put("Roms/PGM/pgm.zip")
        self.put("Imgs/FBNEO/TEST.PNG")
        self.assertEqual(systems(self.root)["WS"], ("wsc", "ws", "zip"))
        self.assertIn("gba", systems(self.root)["GBA"])
        self.assertEqual(art_dir(self.root, "PGM"), "Imgs/FBNEO")
        first, second = scan(self.root)
        self.assertEqual((first.system, first.cover), ("PGM", "Imgs/FBNEO/TEST.PNG"))
        self.assertEqual((second.title, second.cover), ("Wonder", None))

    def test_best_and_nested_rom_share_image_and_save(self):
        self.config("Best/03_Vertical", rompath="./roms_best_vertival",
                    imgpath="../../Imgs/FBNEO", extlist="zip")
        self.config("Best/02_Handheld", rompath="./Roms", imgpath="./Roms", extlist="gba|gb")
        self.put("Best/03_Vertical/roms_best_vertival/0099.zip")
        self.put("Best/02_Handheld/Roms/별빛.gba")
        self.put("Best/02_Handheld/Roms/별빛.png")
        self.put("Roms/FBNEO/Flying/0099.zip")
        self.put("Imgs/FBNEO/0099.png")
        self.put("RetroArch/.retroarch/saves/fbneo/0099.fs")
        first, second, third = scan(self.root)
        self.assertEqual(first.system, "BEST")
        self.assertEqual(first.shared, second.shared)
        self.assertEqual(first.shared, ("Imgs/FBNEO/0099.png", "RetroArch/.retroarch/saves/fbneo/0099.fs"))
        self.assertTrue(first.removable and second.removable)
        self.assertEqual(third.cover, "Best/02_Handheld/Roms/별빛.png")
        self.assertFalse(third.shared)

    def test_game_specific_files_and_no_prefix_matches(self):
        self.put("Roms/ATARI2600/Game.7z")
        self.put("Roms/ATARI2600/Game.ips")
        saves = {
            "Roms/ATARI2600/.stella2014_libretro/Game.0.state",
            "Roms/ATARI2600/.stella2014_libretro/Game.0.png",
            "Roms/ATARI2600/Game.7z.sav",
            "RetroArch/.retroarch/saves/game.srm",
            "RetroArch/.retroarch/states/stella/Game.state1.png",
            "RetroArch/.retroarch/states/stella/Game.state1",
            "RetroArch/.retroarch/states/Game.state.auto",
        }
        for name in saves:
            self.put(name)
        self.put("RetroArch/.retroarch/saves/Game 2.srm")
        self.put("RetroArch/.retroarch/saves/Game2.srm")
        self.put("Emus/NDS/drastic/backup/Game.dsv")
        self.put("Roms/ATARI2600/.stella2014_libretro/ghost.7z")
        game, = scan(self.root)
        self.assertEqual(set(game.saves), saves)
        self.assertEqual(game.size, len(saves) + 2)
        self.assertIn("Roms/ATARI2600/Game.ips", game.files)

    def test_psp_umd_id_and_shared_memory(self):
        descriptor = bytearray(2048)
        descriptor[:6] = b"\x01CD001"
        descriptor[883:894] = b"UTST-00123|"
        self.put("Roms/PSP/Orbit.iso", bytes(0x8000) + descriptor)
        savedata = ".config/ppsspp/PSP/SAVEDATA/UTST00123GAMEDATA/DATA.BIN"
        slot = ".config/ppsspp/PSP/PPSSPP_STATE/UTST00123_1.00_0.undo.ppst"
        self.put(savedata)
        self.put(slot)
        self.put(".config/ppsspp/PSP/SAVEDATA/UTST00124/GAME.BIN")
        memory = "RetroArch/.retroarch/saves/yabasanshiro/backup.bin"
        self.put(memory)
        self.put("Roms/SS/Lights.chd")
        ss, psp = scan(self.root)
        self.assertEqual(set(psp.saves), {savedata, slot})
        self.assertEqual(ss.shared, (memory,))

    def test_nested_playlist_and_disc_specific_saves(self):
        self.put("Roms/PS/Colony.m3u", b"#EXTM3U\ncd1/a.cue\ncd2/b.chd\n")
        self.put("Roms/PS/cd1/a.CUE", b'FILE "track 1.bin" BINARY\n')
        self.put("Roms/PS/cd1/track 1.bin")
        self.put("Roms/PS/cd2/b.chd")
        self.put("RetroArch/.retroarch/saves/Colony.srm")
        self.put("RetroArch/.retroarch/saves/a.srm")
        game, = scan(self.root)
        self.assertEqual(game.title, "Colony")
        self.assertEqual(len(game.files), 6)
        self.assertEqual(len(game.saves), 2)
        self.assertTrue(game.removable)

    def test_gdi_and_shared_track(self):
        for n in (1, 2):
            self.put(f"Roms/DC/Disc {n}.gdi", b'2\n1 0 4 2352 a.bin 0\n2 450 0 2352 "b c.raw" 0\n')
        self.put("Roms/DC/a.bin")
        self.put("Roms/DC/b c.raw")
        games = scan(self.root)
        self.assertEqual(len(games), 2)
        for game in games:
            self.assertEqual(game.shared, ("Roms/DC/a.bin", "Roms/DC/b c.raw"))

    def test_toc_and_tracks_with_spaces(self):
        self.put("Roms/PS/Space.toc", b'CD_ROM\nTRACK MODE1_RAW\nDATAFILE "Disc 01.bin" 00:00:00\n')
        self.put("Roms/PS/Disc 01.bin")
        game, = scan(self.root)
        self.assertEqual(game.files, ("Roms/PS/Space.toc", "Roms/PS/Disc 01.bin"))

    def test_drastic_and_mame_nested_data(self):
        self.put("Roms/NDS/Racing.nds")
        self.put("Emus/NDS/drastic/backup/Racing.dsv")
        self.put("Emus/NDS/drastic/savestates/Racing_0.dss")
        self.put("Roms/MAME/kov3.zip")
        self.put("RetroArch/.retroarch/saves/mame/nvram/kov3/sram")
        self.put("RetroArch/.retroarch/saves/mame/cfg/kov3.cfg")
        self.put("RetroArch/.retroarch/saves/mame/cfg/default.cfg")
        mame, nds = scan(self.root)
        self.assertEqual(len(mame.saves), 2)
        self.assertEqual(len(nds.saves), 2)

    def test_unknown_psp_disc_with_save_storage_is_protected(self):
        self.put("Roms/PSP/Hero.iso", b"damaged")
        self.put(".config/ppsspp/PSP/SAVEDATA/UTST00123GAMEDATA/DATA.BIN")
        game, = scan(self.root)
        self.assertFalse(game.removable)
        self.assertFalse(game.saves)

    def test_unsafe_or_incomplete_references_prevent_removal(self):
        for body in (b"../other.bin", b"D:\\other.bin", b"/other.bin", b"system.sh"):
            path = self.put("Roms/PS/Game.m3u", body)
            with self.assertRaises(ValueError):
                companions(path)
        self.put("Roms/PS/Other.cue", b'FILE "missing.bin" BINARY\n')
        games = scan(self.root)
        self.assertEqual(len(games), 2)
        self.assertFalse(any(g.removable for g in games))

    def test_settings_do_not_redirect_to_unrelated_directories(self):
        self.config("Emus/GBA", imgpath="../../Imgs/../../Private")
        self.config("Best/Fake", rompath="../../Private", extlist="gba")
        self.put("Private/hidden.gba")
        self.put("Private/demo.png")
        self.put("Roms/GBA/demo.gba")
        game, = scan(self.root)
        self.assertEqual(game.files, ("Roms/GBA/demo.gba",))
