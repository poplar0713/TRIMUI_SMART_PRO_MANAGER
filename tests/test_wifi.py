"""Wireless transfer tests using a disposable card and a local socket pair only."""
import os
from pathlib import Path
import socket
from tempfile import TemporaryDirectory
from threading import Event
import unittest
from unittest.mock import Mock, patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import paramiko
from PySide6.QtWidgets import QApplication

from trimui.i18n import LANGUAGES
from trimui.transfer import TransferError
from trimui.wifi import SavePreview, WifiDialog
from trimui import wifi_link as link


class _Server(paramiko.ServerInterface):
    attempts = 0

    def check_auth_password(self, username, password):
        self.attempts += 1
        return paramiko.AUTH_SUCCESSFUL

    def check_channel_request(self, kind, chanid):
        return paramiko.OPEN_SUCCEEDED if kind == "session" else paramiko.OPEN_FAILED_ADMINISTRATIVELY_PROHIBITED


class _Files(paramiko.SFTPServerInterface):
    def __init__(self, server, root):
        super().__init__(server)
        self.root = root

    def _path(self, path):
        path = (self.root / path.lstrip("/")).resolve()
        if not path.is_relative_to(self.root):
            raise ValueError("Not part of the fixture")
        return path

    def lstat(self, path):
        try:
            return paramiko.SFTPAttributes.from_stat(self._path(path).lstat())
        except FileNotFoundError:
            return paramiko.SFTP_NO_SUCH_FILE

    def list_folder(self, path):
        return [paramiko.SFTPAttributes.from_stat(p.lstat(), p.name)
                for p in self._path(path).iterdir()]

    def open(self, path, flags, attr):
        handle = paramiko.SFTPHandle(flags)
        if flags & os.O_WRONLY:
            if not flags & os.O_EXCL:
                return paramiko.SFTP_PERMISSION_DENIED
            handle.writefile = self._path(path).open("xb")
        else:
            handle.readfile = self._path(path).open("rb")
        return handle

    def remove(self, path):
        self._path(path).unlink()
        return paramiko.SFTP_OK

    def rename(self, oldpath, newpath):
        if self._path(newpath).exists():
            return paramiko.SFTP_FAILURE
        self._path(oldpath).rename(self._path(newpath))
        return paramiko.SFTP_OK


class WifiTests(unittest.TestCase):
    def setUp(self):
        root = Path(self.enterContext(TemporaryDirectory())).resolve()
        self.pc = root / "pc"
        self.pc.mkdir()
        self.card = root / "mnt/SDCARD"
        (self.card / "Roms/ATARI2600").mkdir(parents=True)
        (self.card / "RetroArch/.retroarch/saves").mkdir(parents=True)
        a, b = socket.socketpair()
        server = paramiko.Transport(a)
        self.addCleanup(server.close)
        server.add_server_key(paramiko.ECDSAKey.generate())
        server.set_subsystem_handler("sftp", paramiko.SFTPServer, _Files, root)
        login = _Server()
        server.start_server(event=Event(), server=login)
        with patch("trimui.wifi_link.socket.create_connection", return_value=b):
            transport, fingerprint = link.negotiate("192.168.1.20", 22)
        self.addCleanup(transport.close)
        self.assertIn("SHA256:", fingerprint)
        self.assertEqual(login.attempts, 0)
        self.sftp, roots = link.login(transport, "test", "test")
        # Let the in-process peer finish its close-channel reply before Windows
        # tears down the test socket and resets outstanding packets.
        self.addCleanup(server.join, 1)
        self.addCleanup(b.shutdown, socket.SHUT_WR)
        self.addCleanup(self.sftp.close)
        self.assertEqual(login.attempts, 1)
        self.assertEqual([item.name for item in roots], ["Roms", "RetroArch/.retroarch/saves"])

    def test_real_sftp_upload_download_including_saves(self):
        payload = b"sample" * 34000
        for folder, name in [(("Roms", "ATARI2600"), "예제.bin"),
                             (("RetroArch/.retroarch/saves",), "예제.srm")]:
            local = self.pc / name
            local.write_bytes(payload)
            report = Mock()
            link.upload(self.sftp, folder, local, Event(), report)
            report.assert_called_with(len(payload) * 2, len(payload) * 2)
            remote = self.card.joinpath(*folder, name)
            self.assertEqual(remote.read_bytes(), payload)
            self.assertEqual(link.listing(self.sftp, folder), [link.Entry(name, len(payload))])
            local.write_bytes(b"changed")
            with self.assertRaisesRegex(TransferError, "exists"):
                link.download(self.sftp, folder, name, self.pc, Event(), report)
            with self.assertRaisesRegex(TransferError, "exists"):
                link.upload(self.sftp, folder, local, Event(), report)
            self.assertEqual(local.read_bytes(), b"changed")
            self.assertEqual(remote.read_bytes(), payload)
            local.unlink()
            link.download(self.sftp, folder, name, self.pc, Event(), report)
            self.assertEqual(local.read_bytes(), payload)

    def test_cancel_and_corruption_never_publish(self):
        source = self.pc / "Game.bin"
        source.write_bytes(b"a" * 180000)
        folder = ("Roms", "ATARI2600")
        remote = self.card.joinpath(*folder)
        stop = Event()
        with self.assertRaisesRegex(TransferError, "stopped"):
            link.upload(self.sftp, folder, source, stop, lambda *_: stop.set())
        self.assertEqual(list(remote.iterdir()), [])

        def corrupt(done, total):
            if done == total // 2:
                next(remote.glob("*.part")).write_bytes(b"bad")
        with self.assertRaisesRegex(TransferError, "verify"):
            link.upload(self.sftp, folder, source, Event(), corrupt)
        self.assertEqual(list(remote.iterdir()), [])
        self.assertEqual(source.stat().st_size, 180000)

    def test_unsafe_paths_and_wrong_types(self):
        for name in ("..", "CON.bin", "bad:", "bad /x", "test\\file", ".secret", "name."):
            with self.assertRaises(TransferError):
                link.listing(self.sftp, ("Roms", name))
        for folder in (("Apps",), ("Roms/ATARI2600",), ("RetroArch",)):
            with self.assertRaises(TransferError):
                link.listing(self.sftp, folder)
        for filename in ("game.exe", "neogeo.zip", "game.cue", "wrong.gb", "broken.zip"):
            source = self.pc / filename
            source.write_bytes(b"bad")
            with self.assertRaisesRegex(TransferError, "filetype"):
                link.upload(self.sftp, ("Roms", "ATARI2600"), source, Event(), Mock())
        for executable in (b"MZ\x90\0", b"#!/bin/sh", b"\x7fELF"):
            source = self.pc / "renamed.bin"
            source.write_bytes(executable)
            with self.assertRaisesRegex(TransferError, "filetype"):
                link.upload(self.sftp, ("Roms", "ATARI2600"), source, Event(), Mock())
        self.assertEqual(list((self.card / "Roms/ATARI2600").iterdir()), [])

    def test_late_collision_preserves_new_remote_file(self):
        folder = ("Roms", "ATARI2600")
        source = self.pc / "Game.bin"
        source.write_bytes(b"local")
        target = self.card.joinpath(*folder, source.name)

        def collision(done, total):
            if done == total:
                target.write_bytes(b"other")
        with self.assertRaisesRegex(TransferError, "exists"):
            link.upload(self.sftp, folder, source, Event(), collision)
        self.assertEqual(target.read_bytes(), b"other")
        self.assertEqual(list(target.parent.iterdir()), [target])

    def test_sync_copies_only_missing_saves_in_both_directions(self):
        folder = ("RetroArch/.retroarch/saves",)
        remote = self.card / folder[0]
        for path in (self.pc, remote):
            (path / "same.srm").write_bytes(b"same")
            (path / "skip.txt").write_text("ignored")
        (self.pc / "sub").mkdir()
        (self.pc / "sub/game.sav").write_bytes(b"subfolder")
        (self.pc / "pc.sav").write_bytes(b"local")
        (remote / "card.sav").write_bytes(b"card")
        (remote / "both.sav").write_bytes(b"abcd")
        (self.pc / "both.sav").write_bytes(b"efgh")
        plan = link.compare_saves(self.sftp, folder, self.pc, Event(), Mock())
        self.assertEqual({row.name: row.action for row in plan}, {
            "same.srm": "unchanged", "card.sav": "to_pc", "pc.sav": "to_device",
            "both.sav": "conflict"})
        self.assertFalse((self.pc / "card.sav").exists())
        self.assertFalse((remote / "pc.sav").exists())
        copied = link.sync_saves(self.sftp, folder, self.pc, plan, Event(), Mock())
        self.assertEqual(copied, 2)
        self.assertEqual((self.pc / "card.sav").read_bytes(), b"card")
        self.assertEqual((remote / "pc.sav").read_bytes(), b"local")
        self.assertEqual((self.pc / "both.sav").read_bytes(), b"efgh")
        self.assertEqual((remote / "both.sav").read_bytes(), b"abcd")
        self.assertFalse((remote / "sub").exists())
        again = link.compare_saves(self.sftp, folder, self.pc, Event(), Mock())
        self.assertEqual(link.sync_saves(self.sftp, folder, self.pc, again, Event(), Mock()), 0)

    def test_sync_rejects_stale_previews_and_wrong_folders(self):
        folder = ("RetroArch/.retroarch/saves",)
        remote = self.card / folder[0]
        for source, target in ((self.pc, remote), (remote, self.pc)):
            (source / "a.sav").write_bytes(b"before")
            plan = link.compare_saves(self.sftp, folder, self.pc, Event(), Mock())
            (source / "a.sav").write_bytes(b"change")
            with self.assertRaisesRegex(TransferError, "verify"):
                link.sync_saves(self.sftp, folder, self.pc, plan, Event(), Mock())
            self.assertEqual(list(target.iterdir()), [])
            (source / "a.sav").unlink()
        with self.assertRaisesRegex(TransferError, "filetype"):
            link.compare_saves(self.sftp, ("Roms", "ATARI2600"), self.pc, Event(), Mock())


class WifiDialogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    @patch("trimui.wifi_link.socket.create_connection")
    def test_lan_only(self, connect):
        for host in ("127.0.0.1", "0.0.0.0", "example.org", "8.8.8.8", "172.32.1.1", "::1"):
            with self.assertRaises(TransferError):
                link.negotiate(host, 22)
        connect.assert_not_called()

    @patch("trimui.wifi.submit")
    def test_dialog_requires_confirmation_and_clears_password(self, submit):
        for lang in LANGUAGES:
            dialog = WifiDialog(lang)
            self.addCleanup(dialog.close)
            dialog._negotiated((Mock(), "SHA256:sample"), None)
            dialog.user.setText("example")
            dialog.password.setText("value")
            self.assertFalse(dialog.submit.isEnabled())
            dialog.trusted.setChecked(True)
            self.assertTrue(dialog.submit.isEnabled())
            dialog.submit.click()
            self.assertFalse(dialog.password.text())
            self.assertFalse(dialog.user.text())
            dialog._logged_in((Mock(), [link.Entry("Roms")]), None)
            self.assertFalse(dialog.send.isEnabled())
            dialog._show(("Roms", "GBA"), [link.Entry("sample.gba", 1024)])
            self.assertTrue(dialog.sync.isHidden())
            dialog.files.setCurrentRow(0)
            self.assertTrue(dialog.receive.isEnabled())
            dialog.filter.setText("other")
            self.assertFalse(dialog.receive.isEnabled())
            dialog._show(("RetroArch/.retroarch/saves",), [])
            self.assertFalse(dialog.sync.isHidden())
            plan = [link.SaveChange("a.sav", "conflict")]
            preview = SavePreview("pc", "remote", plan, dialog)
            self.assertFalse(preview.apply.isEnabled())
            plan.append(link.SaveChange("b.sav", "to_pc", b"digest"))
            preview = SavePreview("pc", "remote", plan, dialog)
            self.assertTrue(preview.apply.isEnabled())
            self.assertEqual(preview.files.count(), 2)
            dialog._reset()
            self.assertFalse(dialog.trusted.isChecked())
            self.assertIsNone(dialog.transport)
