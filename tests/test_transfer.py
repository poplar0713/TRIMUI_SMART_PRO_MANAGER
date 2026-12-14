"""End-to-end tests on throwaway card layouts. No mounted devices are scanned."""
import json
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

from PySide6.QtGui import QImage

from trimui import transfer
from trimui.library import scan
from trimui.transfer import (
    TransferError, backup, backups, import_save, install, restore,
)


class Transfers(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.pc = Path(tmp.name)
        self.root = self.pc / "card"
        self.vault = self.pc / "보관함"
        self.rom = "Roms/GBA/우주 탐험.gba"
        self.cover = "Imgs/GBA/우주 탐험.png"
        self.save = "RetroArch/.retroarch/saves/우주 탐험.srm"
        self.state = "Roms/GBA/.mgba_libretro/우주 탐험.0.state"
        self.original = {self.rom: b"rom", self.cover: b"cover",
                         self.save: b"save", self.state: b"state"}
        (self.root / "Emus").mkdir(parents=True)
        for name, content in self.original.items():
            self.write(name, content)
        self.game, = scan(self.root)

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)

    def assertError(self, code, fn, *args, **kwargs):
        with self.assertRaises(TransferError) as caught:
            fn(*args, **kwargs)
        self.assertEqual(caught.exception.code, code, caught.exception.detail)

    def assertIntact(self):
        for name, content in self.original.items():
            self.assertEqual((self.root / name).read_bytes(), content)
        self.assertFalse(list(self.root.glob(".trimui-*")))

    def test_roundtrip_including_cover_and_states(self):
        updates = []
        item = backup(self.root, self.vault, self.game, True,
                      lambda done, total: updates.append((done, total)))
        self.assertEqual(updates[-1], (self.game.size, self.game.size))
        self.assertEqual(backups(self.vault), [item])
        for name, content in self.original.items():
            self.assertFalse((self.root / name).exists())
            self.assertEqual((item.root / name).read_bytes(), content)
        restore(self.root, item)
        restore(self.root, item)  # Idempotent.
        self.assertIntact()
        second = backup(self.root, self.vault, self.game)
        self.assertNotEqual(item.folder, second.folder)
        self.assertEqual(len(backups(self.vault)), 2)

    def test_shared_save_is_preserved(self):
        self.write("Roms/MD/우주 탐험.md", b"second game")
        game = next(g for g in scan(self.root) if g.rom == self.rom)
        self.assertIn(self.save, game.shared)
        raw = self.pc / "raw.srm"
        raw.write_bytes(b"must not overwrite")
        self.assertError("shared", import_save, self.root, self.vault, game,
                         raw, overwrite_saves=True)
        self.assertIntact()
        item = backup(self.root, self.vault, game, remove=True)
        self.assertEqual((self.root / self.save).read_bytes(), b"save")
        self.assertEqual((item.root / self.save).read_bytes(), b"save")
        self.write(self.save, b"other game progress")
        self.assertError("shared", restore, self.root, item, overwrite_saves=True)
        self.assertEqual((self.root / self.save).read_bytes(), b"other game progress")
        restore(self.root, item, keep_shared_saves=True, overwrite_saves=True)
        self.assertEqual((self.root / self.rom).read_bytes(), b"rom")
        self.assertEqual((self.root / self.save).read_bytes(), b"other game progress")

    def test_native_emulators_have_no_inferred_retroarch_slots(self):
        for system in ("NDS", "PSP"):
            self.assertIsNone(transfer.save_destination(replace(self.game, system=system), Path("slot.sav")))

    def test_changed_save_requires_explicit_replacement_and_is_backed_up(self):
        item = backup(self.root, self.vault, self.game)
        self.write(self.save, b"more progress")
        self.assertError("conflict", restore, self.root, item, saves_only=True)
        self.assertEqual((self.root / self.save).read_bytes(), b"more progress")
        updates = []
        restore(self.root, item, saves_only=True, overwrite_saves=True,
                progress=lambda done, total: updates.append((done, total)))
        self.assertEqual(updates, sorted(updates))
        self.assertEqual(updates[-1][0], updates[-1][1])
        self.assertIntact()
        previous, = [b for b in backups(self.vault) if b != item]
        self.assertEqual((previous.root / self.save).read_bytes(), b"more progress")

    def test_new_raw_save_and_explicit_import(self):
        source = self.pc / "my.srm"
        source.write_bytes(b"another save")
        self.assertError("conflict", import_save, self.root, self.vault, self.game, source)
        import_save(self.root, self.vault, self.game, source, self.save, overwrite_saves=True)
        self.assertEqual((self.root / self.save).read_bytes(), b"another save")
        self.assertEqual((backups(self.vault)[0].root / self.save).read_bytes(), b"save")
        slot = self.pc / "custom.state1"
        slot.write_bytes(b"new state")
        import_save(self.root, self.vault, scan(self.root)[0], slot)
        self.assertIn("RetroArch/.retroarch/states/우주 탐험.state1", scan(self.root)[0].saves)

    def test_overwrite_does_not_replace_different_rom(self):
        item = backup(self.root, self.vault, self.game)
        self.write(self.rom, b"different edition")
        self.assertError("conflict", restore, self.root, item, overwrite_saves=True)
        self.assertError("conflict", restore, self.root, item, saves_only=True)
        self.assertEqual((self.root / self.rom).read_bytes(), b"different edition")

    def test_stale_or_non_removable_game(self):
        self.assertError("shared", backup, self.root, self.vault,
                         replace(self.game, removable=False), remove=True)
        self.write("RetroArch/.retroarch/states/우주 탐험.state", b"new")
        self.assertError("changed", backup, self.root, self.vault, self.game)
        self.assertError("changed", backup, self.root, self.vault, self.game, remove=True)
        self.assertEqual(backups(self.vault), [])
        self.assertIntact()

    def test_no_space_or_verification_failure_keeps_original(self):
        with patch.object(transfer.shutil, "disk_usage") as usage:
            usage.return_value.free = 0
            self.assertError("space", backup, self.root, self.vault, self.game, True)
        with patch.object(transfer, "_digest", return_value="bad"):
            self.assertError("corrupt", backup, self.root, self.vault, self.game, True)
        self.assertEqual(list(self.vault.iterdir()), [])
        self.assertIntact()

    def test_fat32_file_limit_is_per_file(self):
        with patch.object(transfer, "_fat32", return_value=True):
            self.assertError("format", transfer._space, self.root, {"huge.iso": 2**32})
            with patch.object(transfer.shutil, "disk_usage") as usage:
                usage.return_value.free = 2**34
                transfer._space(self.root, {"a.iso": 2**31, "b.iso": 2**31})

    @unittest.skipIf(transfer.os.name == "nt", "Windows reads the volume type directly")
    def test_fat_volume_type_outside_windows(self):
        for kind, fat in ((b"msdos", True), (b"vfat", True), (b"exfat", False), (b"apfs", False)):
            with patch("PySide6.QtCore.QStorageInfo") as storage:
                storage.return_value.isValid.return_value = True
                storage.return_value.fileSystemType.return_value.data.return_value = kind
                self.assertIs(transfer._fat32(self.root), fat, kind)
        self.assertFalse(transfer._fat32(self.root))

    def test_interrupted_removal_rolls_back_and_keeps_pc_copy(self):
        publish = transfer._publish
        def fail_second(src, target):
            if src == self.root / self.cover:
                raise OSError("simulated media error")
            publish(src, target)
        with patch.object(transfer, "_publish", side_effect=fail_second):
            self.assertError("io", backup, self.root, self.vault, self.game, True)
        self.assertEqual(len(backups(self.vault)), 1)
        self.assertIntact()

    def test_rollback_failure_leaves_staged_files_and_recoverable_backup(self):
        publish = transfer._publish
        def media_failed(src, target):
            if src != self.root / self.rom:
                raise OSError("media no longer writable")
            publish(src, target)
        with patch.object(transfer, "_publish", side_effect=media_failed):
            with self.assertRaises(TransferError) as caught:
                backup(self.root, self.vault, self.game, remove=True)
        self.assertEqual(caught.exception.code, "partial")
        stage = Path(caught.exception.detail)
        self.assertEqual((stage / "old" / self.rom).read_bytes(), b"rom")
        item, = backups(self.vault)
        restore(self.root, item)
        for name, content in self.original.items():
            self.assertEqual((self.root / name).read_bytes(), content)

    def test_changed_bytes_during_removal_restore_the_live_version(self):
        publish = transfer._publish
        def concurrent_save(src, target):
            if src == self.root / self.save:
                self.write(self.save, b"late save")
            publish(src, target)
        with patch.object(transfer, "_publish", side_effect=concurrent_save):
            self.assertError("changed", backup, self.root, self.vault, self.game, True)
        self.assertEqual((self.root / self.save).read_bytes(), b"late save")
        self.assertEqual((self.root / self.rom).read_bytes(), b"rom")
        self.assertEqual((backups(self.vault)[0].root / self.save).read_bytes(), b"save")

    def test_modified_backup_never_partially_restores(self):
        item = backup(self.root, self.vault, self.game, remove=True)
        (item.root / self.state).write_bytes(b"altered payload")
        self.assertError("corrupt", restore, self.root, item)
        self.assertFalse(any((self.root / name).exists() for name in self.original))
        self.assertFalse(list(self.root.glob(".trimui-*")))

    def test_rejects_unsafe_paths_and_malformed_manifest(self):
        self.assertError("unsafe", backup, self.root, self.root / "backups", self.game)
        item = backup(self.root, self.vault, self.game)
        manifest = item.folder / "manifest.json"
        data = json.loads(manifest.read_text("utf-8"))
        for bad in ("Roms/GBA/../../config", "C:/evil", "Roms/GBA/CON.gba",
                    "Roms/GBA/game:stream", "Roms/GBA/..\\..\\evil", "Emus/GBA/launch.sh"):
            data["game"]["files"][-1] = bad
            data["game"]["saves"] = []
            manifest.write_text(json.dumps(data), "utf-8")
            self.assertError("unsafe", restore, self.root, item)
            self.assertEqual(backups(self.vault), [])
        manifest.write_text("incomplete", "utf-8")
        self.assertError("corrupt", restore, self.root, item)
        self.assertIntact()

    def test_rejects_malformed_preview_metadata(self):
        item = backup(self.root, self.vault, self.game)
        manifest = item.folder / "manifest.json"
        original = manifest.read_text("utf-8")
        for key, value in (("cover", False), ("cover", []), ("cover", ""),
                           ("cover", 1), ("created", 20261001), ("size", False)):
            data = json.loads(original)
            (data if key == "created" else data["game"])[key] = value
            manifest.write_text(json.dumps(data), "utf-8")
            self.assertEqual(backups(self.vault), [])

    def test_disconnect_or_missing_card(self):
        self.assertError("card", backup, self.pc, self.vault, self.game, True)
        with patch.object(transfer, "card_token", side_effect=[(1,), (2,)]):
            self.assertError("card", backup, self.root, self.vault, self.game, True)
        self.assertIntact()
        self.assertEqual(backups(self.vault), [])

    def test_install_with_cover_and_supported_extension(self):
        new = self.pc / "별.GBA"
        data = bytearray(4096)
        data[0xB2], data[0xBD] = 0x96, 0x51
        new.write_bytes(data)
        image = self.pc / "art.png"
        self.make_cover(image)
        install(self.root, "GBA", new, image)
        self.assertEqual((self.root / "Roms/GBA/별.GBA").read_bytes(), data)
        self.assertEqual((self.root / "Imgs/GBA/별.png").read_bytes(), image.read_bytes())
        new.write_bytes(b"unrelated")
        self.assertError("conflict", install, self.root, "GBA", new)
        self.assertError("format", install, self.root, "GBA", image)

    def make_cover(self, path):
        cover = QImage(2, 2, QImage.Format_RGB32)
        cover.fill(0xff8877)
        self.assertTrue(cover.save(str(path)))

    def test_install_configured_art_directory(self):
        self.write("Emus/PGM/config.json", b'{"imgpath":"../../Imgs/FBNEO"}')
        (self.root / "Roms/PGM").mkdir()
        new = self.pc / "story.zip"
        with ZipFile(new, "w") as z:
            z.writestr("chip.001", b"test data")
        image = self.pc / "art.png"
        self.make_cover(image)
        install(self.root, "PGM", new, image)
        self.assertEqual((self.root / "Imgs/FBNEO/story.png").read_bytes(), image.read_bytes())
        bios = self.pc / "pgm.zip"
        bios.write_bytes(b"system component")
        self.assertError("format", install, self.root, "PGM", bios)

    def test_multidisc_companions_and_incomplete_descriptor(self):
        (self.root / "Roms/PS").mkdir()
        playlist = self.pc / "disc.m3u"
        playlist.write_text("track.cue", "utf-8")
        cue = self.pc / "track.cue"
        cue.write_text('FILE "track 1.bin" BINARY', "utf-8")
        self.assertError("format", install, self.root, "PS", playlist)
        self.assertEqual(list((self.root / "Roms/PS").iterdir()), [])
        (self.pc / "track 1.bin").write_bytes(b"disc")
        install(self.root, "PS", playlist)
        game = next(g for g in scan(self.root) if g.system == "PS")
        self.assertEqual(len(game.files), 3)
        item = backup(self.root, self.vault, game, True)
        restore(self.root, item)
        self.assertIn(game, scan(self.root))


if __name__ == "__main__":
    unittest.main()
