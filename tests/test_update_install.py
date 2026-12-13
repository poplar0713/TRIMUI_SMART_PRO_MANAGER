"""Exercise Windows update handoff with temporary text files and a stub process."""
from dataclasses import replace
import hashlib
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event
import unittest
from unittest.mock import Mock, patch

from trimui import update_install as updates
from trimui.releases import Release, ReleaseError


OLD = b"original fixture"
NEW = b"updated fixture"
RELEASE = Release("v2.0.0", len(NEW), hashlib.sha256(NEW).hexdigest())


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.directory = Path(self.enterContext(TemporaryDirectory()))
        self.target = self.directory / "매니저 테스트.exe"
        self.target.write_bytes(OLD)
        self.enterContext(patch.object(updates, "__version__", "1.4.0"))
        self.enterContext(patch.object(updates.sys, "executable", str(self.target)))
        self.enterContext(patch.dict(os.environ, {updates._RESTART: ""}))
        self.packaged = self.enterContext(patch.object(updates, "packaged", return_value=True))
        windows = self.enterContext(patch("ctypes.windll", create=True))
        self.drive_type = windows.kernel32.GetDriveTypeW
        self.drive_type.return_value = 3
        self.card = False
        is_dir = Path.is_dir
        self.enterContext(patch.object(Path, "is_dir", lambda path: (
            self.card if path.parent == Path(self.target.anchor) and path.name in ("Roms", "Emus")
            else is_dir(path))))
        self.launch = self.enterContext(patch.object(updates.subprocess, "Popen"))
        self.sleep = self.enterContext(patch.object(updates.time, "sleep"))
        self.download = self.enterContext(patch.object(updates.releases, "download"))
        self.download.side_effect = self.write_candidate

    @staticmethod
    def write_candidate(release, path, report, cancel):
        path.write_bytes(NEW)
        if cancel.is_set():
            raise ReleaseError("cancelled")

    def prepare(self):
        return updates.prepare(RELEASE, Event(), Mock())

    def assert_error(self, code, func, *args):
        with self.assertRaises(ReleaseError) as raised:
            func(*args)
        self.assertEqual(raised.exception.code, code)

    def test_success_acknowledgement_and_cleanup_after_unlock(self):
        pkg = self.prepare()

        def acknowledge():
            self.assertEqual(self.target.read_bytes(), NEW)
            self.assertEqual(pkg.previous.read_bytes(), OLD)
            args, kwargs = self.launch.call_args
            self.assertEqual(args[0], [str(self.target)])
            self.assertEqual(kwargs["cwd"], self.target.parent)
            self.assertEqual(kwargs["env"]["PYINSTALLER_RESET_ENVIRONMENT"], "1")
            os.environ[updates._RESTART] = kwargs["env"][updates._RESTART]
            with patch.object(updates, "__version__", "2.0.0"):
                self.restart = updates.startup_session()
                self.assertIsNone(updates.startup_session())
                self.restart.acknowledge()
            return None

        self.launch.return_value.poll.side_effect = acknowledge
        updates.install(pkg)
        self.assertEqual(self.target.read_bytes(), NEW)
        self.assertTrue((pkg.folder / "started").is_file())
        self.assertEqual(pkg.previous.read_bytes(), OLD)
        unlink = Path.unlink
        locked = True

        def retry(path, *args, **kwargs):
            nonlocal locked
            if locked and path == pkg.previous:
                locked = False
                raise PermissionError()
            return unlink(path, *args, **kwargs)

        with patch.object(Path, "unlink", retry):
            self.restart.clean()
        self.assertFalse(locked)
        self.assertFalse(pkg.folder.exists())
        self.assertEqual(self.target.read_bytes(), NEW)

    def test_source_and_non_newer_updates_never_download(self):
        self.packaged.return_value = False
        self.assert_error("source", self.prepare)
        self.packaged.return_value = True
        for tag in ("v1.3.0", "v1.4.0"):
            self.assert_error("invalid", updates.prepare, replace(RELEASE, tag=tag), Event(), Mock())
        self.download.assert_not_called()
        self.assertEqual(list(self.directory.iterdir()), [self.target])

    def test_cancelled_download_removes_staging_only(self):
        event = Event()
        event.set()
        self.assert_error("cancelled", updates.prepare, RELEASE, event, Mock())
        self.assertEqual(list(self.directory.iterdir()), [self.target])
        self.assertEqual(self.target.read_bytes(), OLD)

    def test_removable_network_and_card_roots_are_not_staged(self):
        for drive_type, card in ((2, False), (4, False), (3, True)):
            self.drive_type.return_value = drive_type
            self.card = card
            self.assert_error("disk", self.prepare)
        self.download.assert_not_called()
        self.assertEqual(list(self.directory.iterdir()), [self.target])

    def test_changed_candidate_target_or_version_is_rejected_before_rename(self):
        for changed in ("candidate", "version", "original"):
            with self.subTest(changed=changed):
                pkg = self.prepare()
                if changed == "candidate":
                    pkg.candidate.write_bytes(b"!" + NEW[1:])
                elif changed == "version":
                    pkg = replace(pkg, release=replace(RELEASE, tag="v1.2.0"))
                else:
                    pkg.target.write_bytes(b"newer local build")
                original = self.target.read_bytes()
                self.assert_error("invalid", updates.install, pkg)
                self.assertEqual(self.target.read_bytes(), original)
                self.assertFalse(pkg.folder.exists())
                self.launch.assert_not_called()

    def test_bad_session_version_or_token(self):
        for value in ("bad", f"{'a'*32}:v0.0.1:{'b'*64}", f"../old:v1.4.0:{'c'*64}"):
            os.environ[updates._RESTART] = value
            self.assert_error("invalid", updates.startup_session)
            self.assertIsNone(updates.startup_session())

    def test_cannot_confirm_or_remove_a_changed_backup(self):
        pkg = self.prepare()
        pkg.previous.write_bytes(b"different content")
        session = updates.Restart(pkg.folder, pkg.original_hash)
        self.assert_error("invalid", session.acknowledge)
        session.clean()
        self.assertFalse((pkg.folder / "started").exists())
        self.assertEqual(pkg.previous.read_bytes(), b"different content")

    def test_child_exits_before_acknowledgement(self):
        pkg = self.prepare()
        self.launch.return_value.poll.return_value = 1
        self.assert_error("failed", updates.install, pkg)
        self.assertEqual(self.target.read_bytes(), OLD)
        self.assertFalse(pkg.folder.exists())

    def test_missing_new_executable_is_restored(self):
        pkg = self.prepare()

        def disappeared():
            self.target.unlink()
            return 1

        self.launch.return_value.poll.side_effect = disappeared
        self.assert_error("failed", updates.install, pkg)
        self.assertEqual(self.target.read_bytes(), OLD)
        self.assertFalse(pkg.folder.exists())

    def test_unresponsive_child_times_out_without_losing_the_original(self):
        pkg = self.prepare()
        self.launch.return_value.poll.return_value = None
        with patch.object(updates, "time") as clock:
            clock.monotonic.side_effect = [0, 1, 91]
            self.assert_error("failed", updates.install, pkg)
        self.assertEqual(self.target.read_bytes(), OLD)
        self.assertFalse(pkg.folder.exists())

    def test_preserve_previous_if_rollback_cannot_rename(self):
        pkg = self.prepare()
        self.launch.side_effect = PermissionError()
        rename = Path.rename

        def blocked(path, target):
            if path == pkg.previous:
                raise PermissionError()
            return rename(path, target)

        with patch.object(Path, "rename", blocked):
            self.assert_error("disk", updates.install, pkg)
        pkg.discard()
        self.assertEqual(pkg.previous.read_bytes(), OLD)
