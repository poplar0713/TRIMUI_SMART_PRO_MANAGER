"""Read-only TG5040 firmware comparison. Never infer a model from a card layout."""

import json
from pathlib import Path
import re
import shutil
from urllib.request import HTTPRedirectHandler, Request, build_opener

from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QCheckBox, QDialog, QHBoxLayout, QLineEdit, QVBoxLayout

from .design import Meter, button, console, label, pretty_size
from .device_text import words
from .jobs import submit
from .library import is_card
from .network import failure_key


NOTES_PAGE = "https://trimui.com/pages/trimui-smart-pro-firmware"
RELEASES_PAGE = "https://github.com/trimui/firmware_smartpro/releases"
_API = "https://api.github.com/repos/trimui/firmware_smartpro/releases/latest"
_LIMIT = 256 * 1024


class _Direct(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        fp.close()
        raise ValueError("Unexpected firmware redirect")


def _numbers(version):
    if not isinstance(version, str) or not re.fullmatch(r"v?[0-9]{1,4}(?:\.[0-9]{1,4}){2}", version):
        raise ValueError("Invalid firmware version")
    return tuple(map(int, version.removeprefix("v").split(".")))


def latest_firmware():
    """Only return the verified repository's stable version, never a supplied URL."""
    req = Request(_API, headers={"User-Agent": "TRIMUI-Smart-Pro-Manager",
                                 "Accept": "application/vnd.github+json"})
    with build_opener(_Direct).open(req, timeout=8) as response:
        raw = response.read(_LIMIT + 1)
        if response.status != 200 or len(raw) > _LIMIT:
            raise ValueError("Invalid response")
    info = json.loads(raw)
    tag = info["tag_name"]
    _numbers(tag)
    if (info["draft"] is not False or info["prerelease"] is not False or
            info["html_url"] != f"{RELEASES_PAGE}/tag/{tag}"):
        raise ValueError("Invalid release")
    return tag.removeprefix("v")


def compare_firmware(installed, latest):
    if not installed:
        return "version_only"
    local, published = _numbers(installed), _numbers(latest)
    if local < published:
        return "new_version"
    return "same_version" if local == published else "ahead"


class DeviceDialog(QDialog):
    def __init__(self, root: Path | None, lang: str, parent=None):
        super().__init__(parent)
        self.t = t = words(lang)
        self.setWindowTitle(t("device"))
        self.setMinimumWidth(500)
        self.resize(575, 480)
        self.latest = None
        self.busy = False
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 20)
        layout.setSpacing(12)
        header = QHBoxLayout()
        header.addWidget(label(t("device"), "heading"), 1)
        handheld = label()
        handheld.setPixmap(console(2))
        header.addWidget(handheld)
        layout.addLayout(header)
        try:
            disk = shutil.disk_usage(root) if root and is_card(root) else None
        except OSError:
            disk = None
        if disk:
            layout.addWidget(label(t("storage", free=pretty_size(disk.free),
                                     total=pretty_size(disk.total)), "badge", True))
            meter = Meter()
            meter.fraction = disk.used / disk.total if disk.total else 0
            layout.addWidget(meter)
        else:
            layout.addWidget(label(t("not_connected"), "muted", True))
        layout.addSpacing(4)
        layout.addWidget(label(t("where_version"), "muted", True))
        self.model = QCheckBox(t("model"))
        layout.addWidget(self.model)
        row = QHBoxLayout()
        self.version = QLineEdit()
        self.version.setMaxLength(16)
        self.version.setPlaceholderText(t("installed"))
        self.version.setAccessibleName(t("installed"))
        row.addWidget(self.version, 1)
        self.check = button(t("check_fw"), self._check, "primary", "refresh")
        row.addWidget(self.check)
        layout.addLayout(row)
        self.status = label("", "badge", True)
        layout.addWidget(self.status)
        self.guide = label("", "note", True)
        layout.addWidget(self.guide)
        layout.addStretch()
        buttons = QHBoxLayout()
        buttons.addWidget(button(t("notes"), lambda: QDesktopServices.openUrl(QUrl(NOTES_PAGE)), "link"))
        self.download = button(t("official"), lambda: QDesktopServices.openUrl(
            QUrl(RELEASES_PAGE + "/latest")), "link")
        buttons.addWidget(self.download)
        buttons.addStretch()
        buttons.addWidget(button(t("close"), self.reject))
        layout.addLayout(buttons)
        self.model.toggled.connect(self._render)
        self.version.textChanged.connect(self._render)
        self._render()

    def _render(self):
        confirmed = self.model.isChecked()
        version = self.version.text().strip()
        self.version.setEnabled(confirmed and not self.busy)
        self.model.setEnabled(not self.busy)
        self.download.setEnabled(confirmed)
        valid = True
        guide = "no_flash"
        status = "fw_idle"
        if confirmed:
            try:
                if version:
                    guide = "new_refresh" if _numbers(version) >= (1, 1, 0) else "old_refresh"
                if self.latest:
                    status = compare_firmware(version, self.latest)
            except ValueError:
                valid = False
                status = "bad_version"
        self.check.setEnabled(confirmed and valid and not self.busy)
        self.status.setText(self.t("fw_busy" if self.busy else status, version=self.latest))
        self.guide.setText(self.t(guide))

    def _check(self):
        self.busy = True
        self._render()
        submit(latest_firmware, self._checked)

    def _checked(self, version, error):
        self.busy = False
        self.latest = version
        self._render()
        if error:
            self.status.setText(self.t(failure_key(error) or "fw_unavailable"))

    def done(self, result):
        if not self.busy:
            super().done(result)
