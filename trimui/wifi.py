"""Handheld discovery, authenticated read-only status and explicit SFTP transfers."""
from functools import partial
from pathlib import Path
from threading import Event

from PySide6.QtCore import QSettings, Qt, QTimer
from PySide6.QtWidgets import (
    QCheckBox, QDialog, QFileDialog, QFormLayout, QGridLayout, QHBoxLayout, QLineEdit,
    QListWidget, QListWidgetItem, QMessageBox, QProgressBar, QPushButton,
    QSpinBox, QStackedWidget, QVBoxLayout, QWidget,
)

from . import wifi_discovery as discovery, wifi_link as link, wifi_monitor
from .design import Combo, MINT, button, icon, label, pretty_size
from .jobs import submit
from .transfer import TransferError
from .wifi_text import words


class WifiDialog(QDialog):
    def __init__(self, lang: str, parent=None, *, settings=None):
        super().__init__(parent)
        self.t = t = words(lang)
        self.setWindowTitle(t("wireless"))
        self.resize(700, 590)
        self.settings = QSettings() if settings is None else settings
        self.saved = discovery.load_pairing(self.settings)
        self.target = self.host_key = None
        self._opened = False
        self._epoch = 0
        self._timer = QTimer(self)
        self._timer.setSingleShot(True)
        self._timer.timeout.connect(self._poll_stats)
        self.transport = self.sftp = None
        self.busy = False
        self.cancel = Event()
        self.folder = ()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 20)
        layout.setSpacing(12)
        header = QHBoxLayout()
        header.addWidget(label(t("wireless"), "heading"))
        header.addStretch()
        self.switch = button(t("stats"), self._switch, symbol="dashboard")
        self.switch.hide()
        header.addWidget(self.switch)
        header.addWidget(label("SFTP", "number"))
        layout.addLayout(header)
        self.pages = QStackedWidget()
        layout.addWidget(self.pages, 1)
        self._address_page()
        self._auth_page()
        self._files_page()
        self._stats_page()
        self.status = label("", "badge", True)
        self.status.setMinimumHeight(20)
        layout.addWidget(self.status)
        self.progress = QProgressBar()
        self.progress.setRange(0, 1000)
        self.progress.setTextVisible(False)
        self.progress.hide()
        layout.addWidget(self.progress)
        footer = QHBoxLayout()
        self.disconnect_button = button(t("disconnect"), self._reset)
        self.disconnect_button.hide()
        footer.addWidget(self.disconnect_button)
        footer.addStretch()
        self.dismiss = button(t("close"), self.reject)
        self.stop = button(t("cancel"), self.cancel.set)
        self.stop.hide()
        footer.addWidget(self.stop)
        footer.addWidget(self.dismiss)
        layout.addLayout(footer)
        for btn in self.findChildren(QPushButton):
            btn.setAutoDefault(False)
        self.address.setFocus()

    def showEvent(self, event):
        super().showEvent(event)
        if not self._opened:
            self._opened = True
            if self.saved:
                # Only the host key handshake is automatic. Login is always manual.
                self._discover(reconnect=True)

    def _page(self):
        page = QWidget()
        self.pages.addWidget(page)
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        return layout

    def _address_page(self):
        t = self.t
        layout = self._page()
        layout.addWidget(label(t("wifi_setup"), "muted", True))
        row = QHBoxLayout()
        self.candidates = Combo()
        self.candidates.setAccessibleName(t("discover"))
        self.candidates.setLayoutDirection(Qt.LeftToRight)
        self.candidates.addItem(t("manual"))
        self.candidates.currentIndexChanged.connect(self._pick)
        row.addWidget(self.candidates, 1)
        row.addWidget(button(t("discover"), lambda: self._discover(), symbol="wifi"))
        layout.addLayout(row)
        row = QHBoxLayout()
        self.address = QLineEdit()
        self.address.setLayoutDirection(Qt.LeftToRight)
        self.address.setPlaceholderText("192.168.1.20")
        self.address.setAccessibleName(t("ip_address"))
        self.address.setMaxLength(15)
        self.port = QSpinBox()
        self.port.setRange(1, 65535)
        self.port.setValue(22)
        self.port.setAccessibleName(t("port"))
        self.port.setMinimumWidth(110)
        self.address.textEdited.connect(lambda: self.candidates.setCurrentIndex(0))
        self.port.valueChanged.connect(self._port_edited)
        row.addWidget(label(t("ip_address")))
        row.addWidget(self.address, 1)
        row.addWidget(label(t("port")))
        row.addWidget(self.port)
        layout.addLayout(row)
        row = QHBoxLayout()
        self.remember = QCheckBox(t("remember"))
        self.remember.setChecked(bool(self.saved))
        row.addWidget(self.remember)
        row.addStretch()
        self.forget = button(t("forget"), self._forget, "link")
        self.forget.setVisible(bool(self.saved))
        row.addWidget(self.forget)
        layout.addLayout(row)
        if self.saved:
            self._set_target(self.saved.device)
        self.connect_button = button(t("show_key"), self._negotiate, "primary", "console")
        layout.addWidget(self.connect_button, 0, Qt.AlignRight)
        layout.addStretch()
        layout.addWidget(label(t("limitations"), "note", True))
        self.address.returnPressed.connect(self._negotiate)

    def _forget(self):
        discovery.store_pairing(self.settings, None)
        self.saved = None
        self.remember.setChecked(False)
        self.forget.hide()
        self.status.clear()
        self.candidates.setCurrentIndex(0)
        self.address.clear()
        self.port.setValue(22)

    def _pick(self):
        device = self.candidates.currentData()
        if device:
            self._set_target(device)

    def _port_edited(self, port):
        device = self.candidates.currentData()
        if device and device.port != port:
            self.candidates.setCurrentIndex(0)

    def _set_target(self, device):
        self.address.setText(device.address)
        self.port.setValue(device.port)

    def _discover(self, *, reconnect=False):
        if self.busy:
            return
        self._busy(True, "discovering")
        self.cancel.clear()
        submit(discovery.discover, partial(self._discovered, reconnect))

    def _discovered(self, reconnect, candidates, error):
        self._busy(False)
        if self.cancel.is_set():
            self.reject()
            return
        self.candidates.clear()
        self.candidates.addItem(self.t("manual"))
        for device in candidates or []:
            self.candidates.addItem(f"TRIMUI   ·   {device.endpoint}", device)
        if reconnect and self.saved:
            target = discovery.reconnect_target(self.saved, candidates or [])
            self.candidates.setCurrentIndex(next((i + 1 for i, d in enumerate(candidates or [])
                                                  if d == target), 0))
            self._set_target(target)
            self._negotiate()
        elif candidates:
            self.candidates.setCurrentIndex(1)
        else:
            self.status.setText(self.t("unavailable" if error else "not_found"))

    def _auth_page(self):
        t = self.t
        layout = self._page()
        layout.addWidget(label(t("verify_key"), "muted", True))
        self.fingerprint = label("", "badge", True)
        self.fingerprint.setLayoutDirection(Qt.LeftToRight)
        self.fingerprint.setTextInteractionFlags(Qt.TextSelectableByMouse)
        layout.addWidget(self.fingerprint)
        self.trusted = QCheckBox(t("key_matches"))
        layout.addWidget(self.trusted)
        form = QFormLayout()
        self.user = QLineEdit()
        self.user.setMaxLength(128)
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.Password)
        self.password.setMaxLength(1024)
        form.addRow(t("username"), self.user)
        form.addRow(t("password"), self.password)
        layout.addLayout(form)
        self.submit = button(t("signin"), self._login, "primary", "check")
        layout.addWidget(self.submit, 0, Qt.AlignRight)
        layout.addStretch()
        self.trusted.toggled.connect(self._validate_login)
        self.user.textChanged.connect(self._validate_login)
        self.password.textChanged.connect(self._validate_login)
        self.password.returnPressed.connect(self._login)
        self._validate_login()

    def _validate_login(self):
        self.submit.setEnabled(bool(self.trusted.isChecked() and self.user.text().strip()
                                    and self.password.text()))

    def _files_page(self):
        t = self.t
        layout = self._page()
        row = QHBoxLayout()
        self.back = button(t("up"), lambda: self._browse(self.folder[:-1]), symbol="back")
        row.addWidget(self.back)
        self.location = label("", "muted", True)
        row.addWidget(self.location, 1)
        row.addWidget(button(t("refresh"), lambda: self._browse(self.folder), symbol="refresh"))
        layout.addLayout(row)
        self.filter = QLineEdit()
        self.filter.setPlaceholderText(t("filename"))
        self.filter.setClearButtonEnabled(True)
        self.filter.textChanged.connect(self._filter)
        layout.addWidget(self.filter)
        self.files = QListWidget()
        self.files.itemActivated.connect(self._open_folder)
        self.files.currentItemChanged.connect(self._selection)
        layout.addWidget(self.files, 1)
        row = QHBoxLayout()
        self.receive = button(t("to_pc"), self._download, symbol="app")
        self.send = button(t("to_device"), self._upload, "primary", "console")
        self.sync = button(t("sync"), self._compare, symbol="refresh")
        self.sync.hide()
        row.addWidget(self.sync)
        row.addWidget(self.receive)
        row.addWidget(self.send)
        layout.addLayout(row)
        layout.addWidget(label(t("file_hint"), "note", True))

    def _stats_page(self):
        layout = self._page()
        layout.addWidget(label(self.t("stats"), "section"))
        grid = QGridLayout()
        grid.setColumnStretch(1, 1)
        grid.setHorizontalSpacing(24)
        side = Qt.AlignRight if self.isRightToLeft() else Qt.AlignLeft
        self.metrics = {}
        self.gauges = {}
        for row, name in enumerate(("battery", "cpu", "memory", "temperature",
                                    "firmware", "network", "card_free")):
            title = label("CPU" if name == "cpu" else self.t(name), "muted")
            title.setAlignment(Qt.AlignVCenter | side | Qt.AlignAbsolute)
            grid.addWidget(title, row, 0)
            metric = label("—", "badge", True)
            metric.setMinimumHeight(31)
            metric.setAlignment(Qt.AlignVCenter | side | Qt.AlignAbsolute)
            gauge = name in ("battery", "cpu", "memory")
            grid.addWidget(metric, row, 1, 1, 1 if gauge else 2)
            if gauge:
                bar = QProgressBar()
                bar.setAccessibleName("CPU" if name == "cpu" else self.t(name))
                bar.setRange(0, 100)
                bar.setTextVisible(False)
                bar.setFixedSize(160, 12)
                self.gauges[name] = bar
                grid.addWidget(bar, row, 2)
            self.metrics[name] = metric
        layout.addLayout(grid)
        layout.addStretch()
        layout.addWidget(label(self.t("live_hint"), "note", True))

    def _switch(self):
        if self.busy or not self.sftp:
            return
        self.status.clear()
        if self.pages.currentIndex() == 3:
            self._timer.stop()
            self.pages.setCurrentIndex(2)
            self.switch.setText(self.t("stats"))
            self.switch.setIcon(icon("dashboard"))
        else:
            self.pages.setCurrentIndex(3)
            self.switch.setText(self.t("files"))
            self.switch.setIcon(icon("folder"))
            self._ticks = None
            for metric in self.metrics.values():
                metric.setText("…")
            for bar in self.gauges.values():
                bar.hide()
            self._poll_stats()

    def _poll_stats(self):
        if not self.sftp or self.pages.currentIndex() != 3:
            return
        # The same SFTP channel may only serve one worker at a time. Closing
        # or disconnecting is still allowed while waiting for the server.
        self.switch.setEnabled(False)
        submit(partial(wifi_monitor.sample, self.sftp, self._ticks),
               partial(self._sampled, self._epoch))

    def _sampled(self, epoch, sample, error):
        if epoch != self._epoch:
            return
        self.switch.setEnabled(True)
        if error or not self.transport.is_active():
            self._reset()
            self.status.setText(self.t("lost"))
            return
        self._ticks = sample.ticks
        unavailable = "—"

        def pair(values):
            return " / ".join(pretty_size(v) for v in values) if values else unavailable

        memory_pct = round(sample.memory[0] * 100 / sample.memory[1]) if sample.memory else None
        for name, value in (("cpu", sample.cpu), ("battery", sample.battery), ("memory", memory_pct)):
            self.gauges[name].setVisible(value is not None)
            if value is not None:
                self.gauges[name].setValue(value)
        battery = unavailable if sample.battery is None else f"{sample.battery}%"
        if sample.charging:
            battery += "   ·   " + self.t(sample.charging)
        self.metrics["battery"].setText(battery)
        cpu = "…" if sample.ticks else unavailable
        self.metrics["cpu"].setText(f"{sample.cpu}%" if sample.cpu is not None else cpu)
        self.metrics["memory"].setText(pair(sample.memory))
        temperature = sample.temperature
        self.metrics["temperature"].setText(unavailable if temperature is None else f"{temperature:.1f} °C")
        self.metrics["firmware"].setText(sample.firmware or unavailable)
        self.metrics["network"].setText(f"SFTP   ·   {self.target.endpoint}")
        self.metrics["card_free"].setText(pair(sample.card))
        self._timer.start(3000)

    def _selection(self):
        current = self.files.currentItem()
        self.receive.setEnabled(bool(current and not current.isHidden()
                                     and current.data(Qt.UserRole).size is not None))

    def _filter(self):
        term = self.filter.text().strip().casefold()
        for i in range(self.files.count()):
            item = self.files.item(i)
            item.setHidden(term not in item.data(Qt.UserRole).name.casefold())
        self._selection()

    def _busy(self, busy, status="", transfer=False):
        self.busy = busy
        self.switch.setEnabled(not busy)
        self.pages.setEnabled(not busy)
        self.dismiss.setEnabled(not busy)
        self.disconnect_button.setEnabled(not busy)
        self.stop.setVisible(transfer)
        self.progress.setVisible(transfer)
        self.progress.setValue(0)
        self.status.setText(self.t(status) if status else "")

    def _negotiate(self):
        if self.busy:
            return
        host = self.address.text().strip()
        if not link.valid_host(host):
            self.status.setText(self.t("address"))
            return
        self.target = discovery.Handheld(host, self.port.value())
        selected = self.candidates.currentData()
        if selected and self.target.endpoint == selected.endpoint:
            self.target = selected
        elif self.saved and self.target.endpoint == self.saved.device.endpoint:
            self.target = self.saved.device
        self._busy(True, "opening")
        submit(partial(link.negotiate, host, self.target.port), self._negotiated)

    def _negotiated(self, result, error):
        self._busy(False)
        if error:
            self.status.setText(self.t("no_ssh"))
            return
        self.transport, fingerprint = result
        if self.saved and self.target and self.saved.recognizes(self.target):
            if self.saved.fingerprint != fingerprint:
                self._reset()
                self.status.setText(self.t("changed_key"))
                return
            self.status.setText(self.t("same_key"))
        self.host_key = fingerprint
        self.fingerprint.setText(f"{self.address.text().strip()}:{self.port.value()}   ·   {fingerprint}")
        self.pages.setCurrentIndex(1)
        self.disconnect_button.show()
        self.trusted.setFocus()

    def _login(self):
        if not self.submit.isEnabled() or not self.transport:
            return
        task = partial(link.login, self.transport, self.user.text().strip(), self.password.text())
        self.password.clear()
        self.user.clear()
        self._busy(True, "opening")
        submit(task, self._logged_in)

    def _logged_in(self, result, error):
        self._busy(False)
        if error:
            self._reset()
            self.status.setText(self.t("auth" if isinstance(error, TransferError)
                                       and error.code == "auth" else "no_sftp"))
            return
        self.sftp, entries = result
        if self.target and self.remember.isChecked():
            self.saved = discovery.Pairing(self.target, self.host_key)
            discovery.store_pairing(self.settings, self.saved)
            self.forget.show()
        elif self.saved:
            discovery.store_pairing(self.settings, None)
            self.saved = None
            self.forget.hide()
        self.switch.show()
        self.pages.setCurrentIndex(2)
        self._show((), entries)

    def _open_folder(self, item):
        entry = item.data(Qt.UserRole)
        if entry.size is None:
            self._browse((*self.folder, entry.name))

    def _browse(self, folder, status=""):
        self._busy(True, "opening")
        submit(partial(link.listing, self.sftp, folder),
               lambda result, error: self._show(folder, result, error, status))

    def _show(self, folder, entries, error=None, status=""):
        self._busy(False, status)
        if error:
            self.status.setText(self.t("err_io"))
            return
        self.folder = folder
        self.location.setText("/".join((link.CARD_ROOT, *folder)))
        self.back.setEnabled(bool(folder))
        self.send.setEnabled(bool(folder) and folder != ("Roms",))
        self.sync.setVisible(bool(folder) and folder[0] != "Roms")
        self.files.clear()
        self.filter.clear()
        for entry in entries:
            directory = entry.size is None
            suffix = "" if directory else f"   ·   {pretty_size(entry.size)}"
            item = QListWidgetItem(entry.name + suffix)
            item.setData(Qt.UserRole, entry)
            item.setIcon(icon("folder", MINT) if directory else icon("games" if folder[0] == "Roms" else "save"))
            self.files.addItem(item)
        self._selection()

    def _confirm(self, name, target):
        box = QMessageBox(self)
        box.setWindowTitle(self.t("wireless"))
        box.setTextFormat(Qt.PlainText)
        box.setText(self.t("confirm_transfer", name=name, target=target))
        ok = box.addButton(self.t("copy_file"), QMessageBox.AcceptRole)
        cancel = box.addButton(self.t("cancel"), QMessageBox.RejectRole)
        box.setDefaultButton(cancel)
        box.exec()
        return box.clickedButton() is ok

    def _upload(self):
        selected, _ = QFileDialog.getOpenFileName(self, self.t("to_device"))
        if selected and self._confirm(Path(selected).name, self.location.text()):
            self._transfer(link.upload, Path(selected))

    def _download(self):
        item = self.files.currentItem()
        if not item:
            return
        entry = item.data(Qt.UserRole)
        selected = QFileDialog.getExistingDirectory(self, self.t("to_pc"))
        if selected and self._confirm(entry.name, selected):
            self._transfer(link.download, entry.name, Path(selected))

    def _compare(self):
        selected = QFileDialog.getExistingDirectory(self, self.t("sync_folder"))
        if not selected:
            return
        self.cancel.clear()
        self._busy(True, "comparing", transfer=True)
        local = Path(selected)
        submit(partial(link.compare_saves, self.sftp, self.folder, local, self.cancel),
               partial(self._preview, local), self._sync_progress)

    def _preview(self, local, plan, error):
        if error:
            self._transferred(None, error)
            return
        self._busy(False)
        if self.cancel.is_set():
            self.status.setText(self.t("stopped"))
            return
        if SavePreview(local, self.location.text(), plan, self).exec():
            self._busy(True, "working", transfer=True)
            submit(partial(link.sync_saves, self.sftp, self.folder, local, plan, self.cancel),
                   self._synced, self._sync_progress)

    def _sync_progress(self, done, total):
        self.progress.setValue(int(1000 * done / total))

    def _synced(self, count, error):
        if error:
            self._busy(False, "sync_partial")
        else:
            self._browse(self.folder, "sync_verified")

    def _transfer(self, operation, *args):
        self.cancel.clear()
        self._busy(True, "working", transfer=True)
        submit(partial(operation, self.sftp, self.folder, *args, self.cancel),
               self._transferred, self._progress)

    def _progress(self, done, total):
        self.progress.setValue(int(1000 * done / total))
        if done > total // 2:
            self.status.setText(self.t("verifying"))

    def _transferred(self, result, error):
        if error:
            code = error.code if isinstance(error, TransferError) else "err_io"
            self._busy(False, "unsafe_name" if code == "unsafe" else code)
        else:
            self._browse(self.folder, "verified")

    def _reset(self):
        self._epoch += 1
        self._timer.stop()
        self.switch.hide()
        self.switch.setText(self.t("stats"))
        self.switch.setIcon(icon("dashboard"))
        self.switch.setEnabled(True)
        self.target = self.host_key = None
        if self.transport:
            self.transport.close()
        self.transport = self.sftp = None
        self.trusted.setChecked(False)
        self.user.clear()
        self.password.clear()
        self.files.clear()
        self.fingerprint.clear()
        self.status.clear()
        self.disconnect_button.hide()
        self.pages.setCurrentIndex(0)

    def done(self, result):
        if self.busy:
            self.cancel.set()
            return
        self._reset()
        super().done(result)


class SavePreview(QDialog):
    def __init__(self, local, remote, plan, parent):
        super().__init__(parent)
        t = parent.t
        self.setWindowTitle(t("sync"))
        self.resize(590, 440)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(22, 18, 22, 18)
        layout.setSpacing(10)
        layout.addWidget(label(t("sync"), "section"))
        layout.addWidget(label(f"{local}\n↕  {remote}", "muted", True))
        layout.addWidget(label(t("sync_help"), "", True))
        self.files = QListWidget()
        layout.addWidget(self.files, 1)
        pending = 0
        summary = []
        for action in ("conflict", "to_pc", "to_device", "unchanged"):
            rows = [row for row in plan if row.action == action]
            summary.append(f"{t(action)} {len(rows)}")
            if action in ("to_pc", "to_device"):
                pending += len(rows)
            for row in rows:
                self.files.addItem(f"{t(action)}   ·   {row.name}")
        layout.addWidget(label("    ".join(summary), "badge", True))
        row = QHBoxLayout()
        row.addStretch()
        dismiss = button(t("cancel") if pending else t("close"), self.reject)
        dismiss.setDefault(True)
        row.addWidget(dismiss)
        self.apply = button(t("copy_missing"), self.accept, "primary")
        self.apply.setAutoDefault(False)
        self.apply.setEnabled(bool(pending))
        row.addWidget(self.apply)
        layout.addLayout(row)
