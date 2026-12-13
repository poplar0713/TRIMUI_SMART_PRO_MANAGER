"""Round-trip tests for PC sources, sync preflight and archive audits on synthetic cards."""
from dataclasses import replace
from datetime import datetime, timedelta
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event
import unittest
from unittest.mock import Mock, patch
from zipfile import ZipFile

from trimui import library, pc_library as pc, storage_ops, sync_ops as sync, transfer as tx
from trimui.grid import Entry


class PCSync(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        home = Path(tmp.name)
        self.root, self.vault, self.input = home / "sdcard", home / "backups", home / "inbox"
        self.input.mkdir()
        for name in ("Imgs", "RetroArch/.retroarch/saves", "Roms/GBA", "Roms/PS", "Roms/GB"):
            (self.root / name).mkdir(parents=True)
        for name in ("GBA", "PS", "GB"):
            emu = self.root / "Emus" / name
            emu.mkdir(parents=True)
            (emu / "config.json").write_text(json.dumps({"launch": "./run.sh"}))
            (emu / "run.sh").write_bytes(b"# sample launcher, never run")
        self.rom = self.root / "Roms/GBA/Dawn.gba"
        self.save = self.root / "RetroArch/.retroarch/saves/Dawn.srm"
        self.image = bytearray(4096)
        self.image[0xb2], self.image[0xbd] = 0x96, 0x51
        self.token = tx.card_token(self.root)
        self.cancel = Event()
        self.report = Mock()
        self.enterContext(patch("trimui.identify.index_file", return_value=home / "no-index"))

    def game(self):
        self.rom.write_bytes(self.image)
        self.save.write_bytes(b"save-a")
        return library.scan(self.root)[0]

    def jobs(self, paths=None, overrides=None, sources=()):
        backups, locals_, _, _ = pc.read_library(self.vault, sources)
        copies = [Entry(b.game, b.root, b) for b in backups]
        copies.extend(Entry(item.game, item.path.parent, source=item.path, local_cover=item.cover)
                      for item in locals_)
        entries = [Entry(g, self.root) for g in library.scan(self.root)]
        return sync.prepare(self.root, self.token, entries, copies, paths,
                            overrides or {}, "en", self.cancel, self.report)

    def perform(self, *selected):
        return sync.apply(self.root, self.token, self.vault, selected, self.cancel, self.report)

    def test_vault_accepts_a_missing_destination_without_accessing_offline_sources(self):
        self.assertEqual(pc.DEFAULT_VAULT, Path.home() / "TRIMUI Backups")
        offline = self.input / "unplugged" / "game.gba"
        new = self.vault / "nested" / "백업"
        stat = Path.stat

        def check_stat(path, *args, **kwargs):
            self.assertFalse(path.is_relative_to(self.input))
            return stat(path, *args, **kwargs)

        with patch.object(Path, "stat", check_stat):
            self.assertEqual(pc.validate_vault(new, {str(offline): "GBA"}, self.root), new)
        self.assertFalse(self.vault.exists())

    def test_vault_rejects_nested_sources_and_cards_in_either_direction(self):
        for path, sources, root, reason in (
                (self.input, [str(self.input)], None, "folder_overlap"),
                (self.input / "copies", [str(self.input)], None, "folder_overlap"),
                (self.input, [str(self.input / "games" / "Dawn.gba")], None, "folder_overlap"),
                (self.root, [], None, "card_folder"),
                (self.root / "Imgs" / "copies", [], None, "card_folder"),
                (self.root.parent, [], self.root, "card_folder"),
                (self.input / "copies", [], self.input, "card_folder")):
            with self.subTest(path=path, sources=sources, root=root):
                with self.assertRaises(tx.TransferError) as caught:
                    pc.validate_vault(path, sources, root)
                self.assertEqual(caught.exception.code, reason)

    def test_vault_rejects_files_drive_roots_and_linked_ancestors(self):
        file = self.input / "game.gba"
        file.write_bytes(b"original")
        for path in (file, file / "copies", Path(file.anchor), Path("relative")):
            with self.subTest(path=path):
                with self.assertRaises(tx.TransferError) as caught:
                    pc.validate_vault(path)
                self.assertEqual(caught.exception.code, "unsafe")
        for method in ("is_symlink", "is_junction"):
            with self.subTest(method=method), patch.object(
                    Path, method, lambda path: path == self.input, create=True):
                with self.assertRaises(tx.TransferError) as caught:
                    pc.validate_vault(self.input / "copies")
                self.assertEqual(caught.exception.code, "unsafe")
        self.assertEqual(file.read_bytes(), b"original")

    def test_source_policy_explains_card_and_folder_conflicts_only_on_request(self):
        self.assertEqual(pc.validate_source(self.input, self.vault, explain=True), self.input)
        for source, vault, reason in (
                (self.input, self.input, "folder_overlap"),
                (self.input, self.input / "copies", "folder_overlap"),
                (self.input, self.input.parent, "folder_overlap"),
                (self.root / "Roms", self.vault, "card_folder"),
                (self.input / "missing", self.vault, "unsafe")):
            for explain in (False, True):
                with self.subTest(source=source, vault=vault, explain=explain):
                    with self.assertRaises(tx.TransferError) as caught:
                        pc.validate_source(source, vault, explain=explain)
                    self.assertEqual(caught.exception.code, reason if explain else "unsafe")

    def test_backup_and_restore_both_directions_are_explicit(self):
        game = self.game()
        job, = self.jobs()
        self.assertFalse(self.vault.exists())
        self.assertEqual(job.state, "card")
        self.assertEqual(job.actions, ("backup",))
        self.assertEqual(sync.preview([(job, "backup")]), (0, game.size, []))
        self.assertEqual(self.perform((job, "backup")), ([job], []))
        self.assertEqual(self.rom.read_bytes(), self.image)
        self.assertEqual(self.save.read_bytes(), b"save-a")
        same, = self.jobs()
        self.assertEqual((same.state, same.actions), ("equal", ()))
        self.rom.unlink()
        self.save.unlink()
        restore, = self.jobs()
        self.assertEqual((restore.state, restore.actions), ("pc", ("restore",)))
        self.assertEqual(sync.preview([(restore, "restore")]), (game.size, 0, []))
        self.assertEqual(self.perform((restore, "restore")), ([restore], []))
        self.assertEqual(self.rom.read_bytes(), self.image)
        self.assertEqual(self.save.read_bytes(), b"save-a")

    def test_bulk_backups_verify_each_copy_and_never_allow_indexed_removal(self):
        game = self.game()
        other = self.rom.with_name("Sunrise.gba")
        other.write_bytes(self.image + b"2")
        jobs = self.jobs()
        self.assertEqual(len(jobs), 2)
        with patch.object(library, "scan", wraps=library.scan) as scan:
            self.assertEqual(self.perform(*[(j, "backup") for j in jobs]), (jobs, []))
            self.assertEqual(scan.call_count, 1)
        self.assertEqual([pc.inspect_backup(b.folder).status for b in tx.backups(self.vault)],
                         ["verified", "verified"])
        self.assertEqual([job.state for job in self.jobs()], ["equal", "equal"])
        with self.assertRaises(tx.TransferError):
            tx.backup(self.root, self.vault, game, remove=True, batch_index={game.rom: game})
        self.assertEqual(self.rom.read_bytes(), self.image)
        self.assertEqual(self.save.read_bytes(), b"save-a")
        self.assertEqual(other.read_bytes(), self.image + b"2")

    def test_different_save_new_backup_reuses_verified_rom_keeps_prior_version(self):
        game = self.game()
        old = tx.backup(self.root, self.vault, game)
        self.save.write_bytes(b"save-b")
        job, = self.jobs()
        self.assertEqual(job.state, "different")
        self.assertEqual(set(job.actions), {"backup", "restore"})
        self.assertFalse(job.safe)
        self.assertEqual(job.sizes, ((game.saves[0], 6),))
        with patch.object(tx, "_copy", wraps=tx._copy) as copied:
            self.assertEqual(self.perform((job, "backup")), ([job], []))
            sources = copied.call_args.args[0]
            self.assertEqual(sources[game.rom], old.root / game.rom)
            self.assertEqual(sources[game.saves[0]], self.save)
        latest, original = tx.backups(self.vault)
        self.assertEqual(original, old)
        self.assertEqual((latest.root / game.saves[0]).read_bytes(), b"save-b")
        self.assertEqual((old.root / game.saves[0]).read_bytes(), b"save-a")
        linked, = self.jobs()
        self.assertEqual(linked.backup, latest)
        self.assertEqual(linked.state, "equal")
        # Versions have independent contents even after an older file is lost.
        (old.root / game.rom).unlink()
        self.assertEqual(pc.inspect_backup(latest.folder).status, "verified")

    def test_restore_save_before_replacing_makes_an_undo_copy(self):
        game = self.game()
        tx.backup(self.root, self.vault, game)
        self.save.write_bytes(b"save-b")
        job, = self.jobs()
        self.assertEqual(self.perform((job, "restore")), ([job], []))
        self.assertEqual(self.save.read_bytes(), b"save-a")
        latest, earlier = tx.backups(self.vault)
        self.assertEqual((latest.root / game.saves[0]).read_bytes(), b"save-b")
        self.assertEqual((earlier.root / game.saves[0]).read_bytes(), b"save-a")
        self.assertTrue(latest.recovery)
        self.assertEqual(self.jobs()[0].state, "equal")
        self.assertEqual(sync.preview([(job, "restore")])[1], game.size)

    def test_stale_review_even_same_length_save_rejected(self):
        game = self.game()
        tx.backup(self.root, self.vault, game)
        self.save.write_bytes(b"save-b")
        job, = self.jobs()
        self.save.write_bytes(b"save-c")
        completed, failed = self.perform((job, "restore"))
        self.assertFalse(completed)
        self.assertEqual(failed[0][1].code, "changed")
        self.assertEqual(self.save.read_bytes(), b"save-c")
        self.assertEqual(len(tx.backups(self.vault)), 1)

    def test_wrong_card_and_changed_rom_cannot_overwrite(self):
        game = self.game()
        saved = tx.backup(self.root, self.vault, game)
        self.rom.write_bytes(b"different")
        job, = self.jobs()
        self.assertEqual(job.state, "conflict")
        self.assertNotIn("restore", job.actions)
        with self.assertRaises(tx.TransferError):
            self.perform((job, "restore"))
        for operation in (lambda: tx.backup(self.root, self.vault, game, expected_token=("wrong",)),
                          lambda: tx.restore(self.root, saved, expected_token=("wrong",))):
            with self.assertRaises(tx.TransferError) as error:
                operation()
            self.assertEqual(error.exception.code, "card")
        with patch.object(tx, "card_token", return_value=("replacement",)):
            completed, failed = self.perform((job, "backup"))
            self.assertFalse(completed)
            self.assertEqual(failed[0][1].code, "card")
            with self.assertRaises(tx.TransferError):
                self.jobs()
        self.assertEqual(self.rom.read_bytes(), b"different")
        self.assertEqual(len(tx.backups(self.vault)), 1)

    def test_audit_identifies_all_damaged_files_and_invalid_or_missing_manifests(self):
        game = self.game()
        ok, corrupt, invalid, missing = (tx.backup(self.root, self.vault, game) for _ in range(4))
        (corrupt.root / game.rom).write_bytes(b"broken")
        (corrupt.root / game.saves[0]).unlink()
        (invalid.folder / "manifest.json").write_bytes(b"bad metadata")
        (missing.folder / "manifest.json").unlink()
        for name in ("Display Names", "Save History", ".incoming-staged"):
            (self.vault / name).mkdir()
        rows = {a.folder: a for a in pc.audit(self.vault, self.cancel, self.report)}
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[ok.folder].status, "verified")
        self.assertEqual(set(rows[corrupt.folder].problems),
                         {("broken", game.rom), ("missing", game.saves[0])})
        for item in (invalid, missing):
            self.assertEqual(rows[item.folder].problems, (("unreadable", "manifest.json"),))
        self.report.assert_called_with(4, 4)
        backups, _, _, bad = pc.read_library(self.vault, [])
        self.assertEqual(set(bad), {invalid.folder, missing.folder})
        self.assertEqual({b.folder for b in backups}, {ok.folder, corrupt.folder})
        job, = self.jobs()
        self.assertEqual(job.state, "broken")
        self.assertNotIn("restore", job.actions)
        self.cancel.set()
        with self.assertRaises(InterruptedError):
            pc.audit(self.vault, self.cancel, self.report)

    def test_untrusted_source_paths_deduplication_and_linked_rom(self):
        game = self.game()
        same = self.input / self.rom.name
        same.write_bytes(self.image)
        cover = same.with_suffix(".png")
        cover.write_bytes(b"placeholder")
        src = [(self.input, ""), (same, "GBA"), (self.root, ""), (self.rom, "")]
        _, local, errors, _ = pc.read_library(self.vault, src)
        self.assertEqual(len(local), 1)
        self.assertEqual(local[0].cover, cover)
        self.assertEqual(local[0].game.rom, game.rom)
        self.assertEqual(set(errors), {str(self.root), str(self.rom)})
        cover.unlink()
        job, = self.jobs(sources=[(self.input, "")])
        self.assertEqual(job.state, "linked")
        self.assertEqual(job.actions, ("backup",))
        self.assertEqual(self.perform((job, "backup")), ([job], []))
        self.assertEqual(self.jobs(sources=[(self.input, "")])[0].state, "equal")
        with self.assertRaises(tx.TransferError):
            pc.validate_source(self.vault, self.vault)

    def test_multi_file_install_only_selected_and_cancel_or_retry(self):
        a, b = self.input / "A.gba", self.input / "B.gba"
        for path in a, b:
            path.write_bytes(self.image)
        first, second = self.jobs([self.input, a])
        self.assertTrue(first.safe and second.safe)
        self.assertFalse((self.root / first.target).exists())
        self.assertEqual(sync.preview([(first, "install"), (second, "install")]), (8192, 0, []))
        self.cancel.set()
        self.assertEqual(self.perform((first, "install")), ([], []))
        self.cancel.clear()
        b.write_bytes(b"changed")
        done, failed = self.perform((first, "install"), (second, "install"))
        self.assertEqual(done, [first])
        self.assertEqual(failed[0][0], second)
        self.assertEqual((self.root / first.target).read_bytes(), self.image)
        self.assertFalse((self.root / second.target).exists())
        b.write_bytes(self.image)
        equal, retry = self.jobs([a, b])
        self.assertEqual((equal.state, equal.actions), ("equal", ()))
        self.assertEqual(self.perform((retry, "install")), ([retry], []))
        self.assertEqual((self.root / retry.target).read_bytes(), self.image)

    def test_duplicate_destinations_detected_before_batch_write(self):
        a, b = self.input / "Dawn.gba", self.input / "extra/dawn.gba"
        b.parent.mkdir()
        for path in a, b:
            path.write_bytes(self.image)
        first, second = self.jobs([a, b])
        selected = [(first, "install"), (second, "install")]
        self.assertTrue(sync.preview(selected)[2])
        with self.assertRaises(tx.TransferError) as caught:
            self.perform(*selected)
        self.assertEqual(caught.exception.code, "conflict")
        self.assertFalse(self.rom.exists())

    def test_cue_bundle_collapsed_and_ambiguous_zip_needs_choice(self):
        folder = self.input / "PS"
        folder.mkdir()
        cue, track = folder / "Disc.cue", folder / "Track.bin"
        cue.write_text('FILE "Track.bin" BINARY\n TRACK 01 MODE1/2352')
        track.write_bytes(b"track")
        archive = self.input / "bundle.zip"
        with ZipFile(archive, "w") as zf:
            zf.writestr("one.gb", b"GB")
            zf.writestr("two.gba", self.image)
        regular = self.input / "single.zip"
        with ZipFile(regular, "w") as zf:
            zf.writestr("Dawn.gba", self.image)
        jobs = {j.source: j for j in self.jobs([self.input])}
        self.assertEqual(set(jobs), {cue, archive, regular})
        self.assertEqual((jobs[archive].state, jobs[archive].actions), ("choose_system", ()))
        self.assertEqual(jobs[regular].system, "GBA")
        self.assertEqual(jobs[cue].system, "PS")
        self.assertEqual(len(jobs[cue].sizes), 2)
        self.assertEqual(self.perform((jobs[cue], "install")), ([jobs[cue]], []))
        self.assertEqual((self.root / "Roms/PS/Track.bin").read_bytes(), b"track")
        self.assertEqual((self.root / "Roms/PS/Disc.cue").read_bytes(), cue.read_bytes())

    def test_recommendation_guards_and_prioritizes_completed_games(self):
        now = datetime(2026, 12, 1)
        game = self.game()

        def candidate(title, age, reclaim, recent=False, removable=True):
            g = replace(game, rom=title, title=title, removable=removable)
            played = now - timedelta(days=age) if age is not None else None
            return storage_ops.Candidate(g, reclaim, played, recent)

        blocked = [candidate("Unknown", None, 900), candidate("Recent", 150, 900, True),
                   candidate("Ongoing", 4, 900), candidate("Locked", 190, 900, removable=False)]
        old = candidate("Old", 190, 500)
        completed = candidate("Done", 40, 500)
        big = candidate("Big", 35, 1500)
        self.assertFalse(storage_ops.recommend(blocked, 1, now=now))
        self.assertEqual(storage_ops.recommend(blocked, 1, now=now, undated=True), [blocked[0]])
        self.assertEqual(storage_ops.recommend(blocked + [old, completed], 400, {"Done"}, now), [completed])
        self.assertEqual(storage_ops.recommend([old, completed, big], 1200, now=now), [big])
        self.assertEqual(storage_ops.candidates(self.root, [game], self.token, favorites=[game]), [])
        self.assertEqual(storage_ops.candidates(self.root, [game], self.token, protected=[game]), [])
        self.assertEqual(self.save.read_bytes(), b"save-a")
