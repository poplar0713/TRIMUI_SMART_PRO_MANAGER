"""App update UI. A background check never initiates installation."""
from functools import partial
from threading import Event

from PySide6.QtCore import QObject, QSize, Qt, QTimer, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QApplication, QCheckBox, QHBoxLayout, QProgressBar

from . import __version__, releases, update_install
from .design import LILAC, MINT, button, icon, label, pretty_size
from .dialogs import Panel
from .jobs import submit
from .network import failure_key


class UpdatePanel(Panel):
    def __init__(self, updater):
        self.updater = updater
        t = updater.manager.t
        super().__init__(updater.manager, t("upd_title"), 485)
        self.setFixedWidth(500)
        header = QHBoxLayout()
        mark = label()
        mark.setPixmap(icon("update", LILAC).pixmap(24))
        header.addWidget(mark)
        header.addWidget(label(t("upd_title"), "section"), 1)
        header.addWidget(label(f'{t("upd_current")}   v{__version__}', "number"))
        self.body.addLayout(header)
        self.status = label("", "", True)
        self.status.setStyleSheet("font-weight:600; font-size:16px;")
        self.body.addWidget(self.status)
        self.detail = label("", "muted", True)
        self.body.addWidget(self.detail)
        self.bar = QProgressBar()
        self.bar.setTextVisible(False)
        self.body.addWidget(self.bar)
        self.caption = label("", "note", True)
        self.body.addWidget(self.caption)
        self.auto = QCheckBox(t("upd_auto"))
        self.auto.setCursor(Qt.PointingHandCursor)
        self.auto.setChecked(updater.enabled)
        self.auto.toggled.connect(updater.set_auto)
        self.auto.setVisible(update_install.packaged())
        self.body.addWidget(self.auto)
        self.link = button("", self.open_page, "link")
        self.body.addWidget(self.link, 0, Qt.AlignLeft)
        buttons = QHBoxLayout()
        self.dismiss = button("", self.reject)
        self.dismiss.setDefault(True)
        self.check = button(t("upd_check"), updater.check)
        self.install = button(t("upd_install"), updater.begin, "primary")
        self.install.setAutoDefault(False)
        buttons.addWidget(self.dismiss)
        buttons.addStretch()
        buttons.addWidget(self.check)
        buttons.addWidget(self.install)
        self.body.addLayout(buttons)
        self.render()

    def open_page(self):
        release = self.updater.release
        page = release.page if release else releases.LATEST_PAGE
        QDesktopServices.openUrl(QUrl(page))

    def render(self):
        t, u = self.t, self.updater
        state = u.state
        ready = state == "available"
        busy = u.busy
        available = ready and update_install.packaged()
        version = u.release.tag[1:] if ready else __version__
        self.status.setText(t(u.failure or "upd_" + state, version=version))
        self.detail.setText(t("upd_ready" if available else "upd_note"))
        self.detail.setVisible(not busy)
        self.auto.setEnabled(not busy)
        self.link.setText(t("upd_manual" if state in ("network", "invalid", "disk", "failed")
                            else "upd_release") + "  ↗")
        self.link.setVisible(not busy)
        self.check.setVisible(not busy and not available)
        self.check.setEnabled(state != "checking")
        self.install.setVisible(available)
        self.dismiss.setText(t("cancel" if busy else "upd_later" if ready else "close"))
        self.dismiss.setEnabled(state != "installing")
        self.caption.setVisible(ready or busy)
        if ready:
            manual = "upd_mac" if update_install.mac_app() else "upd_source"
            self.caption.setText(f"{releases.ASSET_NAME}   ·   {pretty_size(u.release.size)}"
                                 if available else t(manual))
        elif busy:
            self.caption.setText(u.release.tag + "   ·   " + releases.ASSET_NAME)
        self.bar.setVisible(busy or state == "checking")
        self.bar.setRange(0, 0)
        self.adjustSize()

    def reject(self):
        if self.updater.busy:
            if self.updater.state != "installing":
                self.updater.cancel.set()
                self.dismiss.setEnabled(False)
            return
        super().reject()


class Updater(QObject):
    def __init__(self, manager):
        super().__init__(manager)
        self.manager = manager
        self.state = "idle"
        self.failure = None
        self.release = None
        self.dialog = None
        self.cancel = Event()
        self.enabled = manager.settings.value("updates/auto", True, type=bool)
        self.button = button("", self.open_panel)
        self.button.setIconSize(QSize(16, 16))
        self.button.setFixedHeight(30)
        self.localize()

    @property
    def busy(self):
        return self.state in ("downloading", "verifying", "installing")

    def localize(self):
        t = self.manager.t
        ready = self.state == "available"
        version = self.release.tag if ready else "v" + __version__
        color = MINT if ready or self.state == "success" else LILAC
        self.button.setStyleSheet(f"""
            QPushButton {{min-height:28px; font-size:13px; padding:0 5px;
                          color:{color}; background:#24253b; border-color:#373950;}}
            QPushButton:hover, QPushButton:focus {{background:#353653; border-color:{color};}}""")
        self.button.setIcon(icon("update", color))
        self.button.setText(f' {t("upd_sidebar")}   {version}')
        tip = t("upd_available", version=version[1:]) if ready else t("upd_title")
        if self.state == "success":
            tip = t("upd_success", version=__version__)
        self.button.setToolTip(tip)
        self.button.setAccessibleName(tip)

    def set_auto(self, checked):
        self.enabled = checked
        self.manager.settings.setValue("updates/auto", checked)

    def startup(self, restarted=False):
        if restarted:
            self.change("success")
        elif self.enabled and (update_install.packaged() or update_install.mac_app()):
            QTimer.singleShot(1000, self.automatic_check)

    def automatic_check(self):
        if self.enabled and self.state == "idle" and not self.manager.closed:
            if self.manager.progress:
                QTimer.singleShot(3000, self.automatic_check)
            else:
                self.check(automatic=True)

    def open_panel(self):
        if not self.dialog and not self.manager.closed and not self.manager.progress:
            self.dialog = UpdatePanel(self)
            self.dialog.finished.connect(self.closed)
            self.dialog.open()

    def closed(self):
        self.dialog = None

    def change(self, state, error=None):
        self.state = state
        self.failure = failure_key(error) if state == "network" else None
        self.localize()
        if self.dialog:
            self.dialog.render()

    def check(self, *, automatic=False):
        if self.busy or self.state == "checking" or self.manager.progress or self.manager.closed:
            return
        self.release = None
        self.change("checking")
        submit(releases.fetch_latest, partial(self.checked, automatic))

    def checked(self, automatic, release, error):
        if self.manager.closed:
            return
        if error:
            self.change(error.code if isinstance(error, releases.ReleaseError) else "network", error)
            return
        self.release = release
        if not release.newer_than(__version__):
            self.change("latest")
            return
        self.change("available")
        # No popup over an ongoing transfer, another dialog or an inactive window.
        # The version button stays highlighted until the user chooses to update.
        if (automatic and self.enabled and not self.manager.capturing and self.manager.isActiveWindow()
                and not QApplication.activeModalWidget()):
            self.open_panel()

    def begin(self):
        if (self.state != "available" or not self.dialog or self.manager.progress or self.manager.capturing
                or self.manager.closed or not update_install.packaged()):
            return
        self.cancel = Event()
        self.change("downloading")
        submit(partial(update_install.prepare, self.release, self.cancel),
               self.prepared, self.progress)

    def progress(self, done, total):
        if not self.dialog or self.state != "downloading":
            return
        if done == total:
            self.change("verifying")
        else:
            self.dialog.bar.setRange(0, 1000)
            self.dialog.bar.setValue(int(done * 1000 / max(1, total)))
            self.dialog.caption.setText(f"{pretty_size(done)}   /   {pretty_size(total)}")

    def prepared(self, package, error):
        if self.cancel.is_set() or getattr(error, "code", "") == "cancelled":
            if package:
                package.discard()
            self.change("available")
        elif error:
            self.change(error.code if isinstance(error, releases.ReleaseError) else "disk", error)
        elif self.manager.progress or self.manager.closed:
            package.discard()
            self.change("busy")
        else:
            self.manager.settings.sync()
            self.change("installing")
            submit(partial(update_install.install, package), self.installed)

    def installed(self, result, error):
        if error:
            self.change(getattr(error, "code", "failed"))
            return
        # The verified replacement has created its own main window.
        self.state = "success"
        if self.dialog:
            self.dialog.accept()
        self.manager.close()
