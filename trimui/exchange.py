"""PC source selection, backup audit and an explicit, non-destructive sync preview."""
from __future__ import annotations

from collections import Counter
from datetime import datetime
from functools import partial
from html import escape
import shutil
from threading import Event

from PySide6.QtCore import Qt, QSignalBlocker
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QDialog, QHBoxLayout, QHeaderView, QLineEdit, QListWidget, QProgressBar,
    QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget,
)

from . import cache_status, pc_library as pc, sync_ops as ops, transfer as tx
from .design import Combo, MINT, button, label, pretty_size
from .dialogs import Panel, message
from .jobs import submit
from .library_text import language
from .personal import key


def _apply_with_status(root, token, vault, selected, lang, cancel, report):
    completed, failed = ops.apply(root, token, vault, selected, cancel, report)
    copied = {id(job) for job in completed}
    targets = [(job.system, job.target) for job, action in selected
               if action in ("install", "restore") and id(job) in copied]
    note = cache_status.after_copy(root, token, targets, lang) if targets and not cancel.is_set() else ""
    return completed, failed, note


def _table(headers, stretch=0):
    tree = QTreeWidget()
    tree.setRootIsDecorated(False)
    tree.setUniformRowHeights(True)
    tree.setHeaderLabels(headers)
    tree.setStyleSheet("""
        QTreeWidget {background:#171b28;border:1px solid #383d57;border-radius:8px;outline:0;}
        QTreeWidget::item {padding:7px 3px;border-bottom:1px solid #272b3d;}
        QTreeWidget::item:selected {background:#393356;}
        QHeaderView::section {background:#292e42;color:#d7caff;border:none;padding:8px;}
    """)
    head = tree.header()
    head.setStretchLastSection(False)
    for i in range(len(headers)):
        head.setSectionResizeMode(i, QHeaderView.Stretch if i == stretch else QHeaderView.ResizeToContents)
    return tree


class Work(QDialog):
    """Complete the current transaction before allowing the owner to refresh."""
    def __init__(self, owner, title):
        super().__init__(owner)
        self.owner = owner
        self.t = language(owner.lang)
        self.setWindowTitle(self.t(title))
        self.resize(min(990, self.screen().availableGeometry().width() - 55),
                    min(680, self.screen().availableGeometry().height() - 60))
        self.setWindowFlag(Qt.WindowContextHelpButtonHint, False)
        self.changed = False
        self.cancel = None
        outer = QVBoxLayout(self)
        outer.setContentsMargins(22, 18, 22, 18)
        outer.setSpacing(12)
        self.panel = QWidget()
        self.body = QVBoxLayout(self.panel)
        self.body.setContentsMargins(0, 0, 0, 0)
        self.body.setSpacing(12)
        outer.addWidget(self.panel, 1)
        footer = QHBoxLayout()
        self.status = label("", "muted", True)
        self.progress = QProgressBar()
        self.progress.setRange(0, 1000)
        self.progress.setFixedWidth(160)
        self.progress.setTextVisible(False)
        self.progress.hide()
        self.close_btn = button(self.t("close"), self.reject)
        footer.addWidget(self.status, 1)
        footer.addWidget(self.progress)
        footer.addWidget(self.close_btn)
        outer.addLayout(footer)

    def run(self, worker, done, key_name="scanning"):
        if self.cancel:
            return
        self.cancel = Event()
        self.progress.setRange(0, 0)
        self.progress.show()
        self.panel.setEnabled(False)
        self.close_btn.setText(self.t("cancel"))
        self.status.setText(self.t(key_name))
        submit(partial(worker, self.cancel), partial(self.finish, done), self.advance)

    def advance(self, n, total):
        self.progress.setRange(0, 1000)
        self.progress.setValue(n * 1000 // max(total, 1))

    def finish(self, done, result, error):
        stopped = self.cancel.is_set()
        self.cancel = None
        self.panel.setEnabled(True)
        self.close_btn.setText(self.t("close"))
        self.close_btn.setEnabled(True)
        self.progress.hide()
        self.status.clear()
        if error and not (stopped and isinstance(error, InterruptedError)):
            self.status.setText(self.t("error"))
            self.owner.failure(error)
        elif not stopped:
            done(result)
        if stopped:
            if result and hasattr(self, "executing"):
                completed, failures = result[:2]
                self.status.setText(f"{len(completed)} / {len(self.executing)}")
                if failures:
                    self.owner.failure(failures[0][1])
                else:
                    message(self, self.t("sync"), self.status.text() + "\n" + self.t("updated"))
            super().reject()

    def reject(self):
        if self.cancel:
            self.cancel.set()
            self.close_btn.setEnabled(False)
            self.status.setText(self.t("stay"))
        else:
            super().reject()

    def closeEvent(self, event):
        if self.cancel:
            event.ignore()
            self.reject()
        else:
            super().closeEvent(event)


def audit_key(vault):
    return "pc/audit/" + key(str(vault))


class Audit(Work):
    def __init__(self, owner):
        super().__init__(owner, "audit")
        t = self.t
        self.vault = owner.vault
        head = QHBoxLayout()
        self.caption = label("", "badge", True)
        head.addWidget(self.caption, 1)
        head.addWidget(button(t("audit"), self.scan, "primary", "search"))
        self.body.addLayout(head)
        self.tree = _table([t("folder"), t("state"), t("stamp")])
        self.tree.currentItemChanged.connect(self.select)
        self.body.addWidget(self.tree, 1)
        self.problems = QListWidget()
        self.problems.setMaximumHeight(126)
        self.body.addWidget(self.problems)
        self.body.addWidget(button(t("open"), self.open), 0, Qt.AlignRight)
        self.caption.setText(f"SHA-256   ·   {self.vault}")
        self.scan()

    def scan(self):
        self.run(partial(pc.audit, self.vault), self.loaded)

    def loaded(self, results):
        self.tree.clear()
        for result in sorted(results, key=lambda row: row.status == "verified"):
            item = QTreeWidgetItem([result.folder.name, self.t(result.status), result.stamp.replace("T", " ")])
            item.setData(0, Qt.UserRole, result)
            item.setForeground(1, QColor(MINT if not result.problems else "#ffa4af"))
            self.tree.addTopLevelItem(item)
        n = sum(not r.problems for r in results)
        stamp = datetime.now().isoformat(sep=" ", timespec="minutes")
        self.owner.settings.setValue(audit_key(self.vault), f"{stamp}   ·   {n}/{len(results)}")
        self.status.setText(f'{self.t("verified")}   {n}/{len(results)}' if results else self.t("no_backup"))
        self.problems.clear()
        if results:
            self.tree.setCurrentItem(self.tree.topLevelItem(0))

    def select(self, current, _previous):
        self.problems.clear()
        if current:
            r = current.data(0, Qt.UserRole)
            for kind, path in r.problems:
                self.problems.addItem(self.t(kind) + "   ·   " + path)
            if not r.problems:
                self.problems.addItem("✓   SHA-256   ·   " + self.t("verified"))

    def open(self):
        if item := self.tree.currentItem():
            self.owner.open_folder(item.data(0, Qt.UserRole).folder)


class Exchange(Work):
    def __init__(self, owner, paths=None, overrides=None, covers=None):
        super().__init__(owner, "batch" if paths is not None else "sync")
        self.paths = paths
        self.overrides = overrides or {}
        self.covers = covers or {}
        self.root, self.token, self.vault = owner.root, owner.token, owner.vault
        self.failed_only = None
        self.items = []
        t = self.t
        batch = paths is not None
        action = t("select_passed" if batch else "select_safe")
        self.selection_hint = label(t("passed_tip") if batch else t("sync_tip", action=action), "muted", True)
        self.body.addWidget(self.selection_hint)
        row = QHBoxLayout()
        self.query = QLineEdit(placeholderText=t("search"))
        self.query.setClearButtonEnabled(True)
        self.query.textChanged.connect(self.filter)
        row.addWidget(self.query, 1)
        self.scope = Combo()
        self.scope.currentIndexChanged.connect(self.filter)
        row.addWidget(self.scope)
        self.select_button = button(action, self.suggest)
        hint = t("passed_tip") if batch else t("select_tip", pc=t("pc"), card=t("card"))
        self.select_button.setToolTip(f"<qt>{escape(hint)}</qt>")
        self.select_button.setAccessibleDescription(hint)
        row.addWidget(self.select_button)
        row.addWidget(button(t("clear_all"), self.clear, "link"))
        self.body.addLayout(row)
        self.tree = _table([t("rom"), t("system"), t("state"), "SD / PC", t("direction")])
        # Keep content-based column sizing bounded even for a large SD card.
        self.tree.header().setResizeContentsPrecision(64)
        self.tree.currentItemChanged.connect(self.details)
        self.tree.itemChanged.connect(self.update_selection)
        self.body.addWidget(self.tree, 1)
        row = QHBoxLayout()
        self.detail = label("", "muted", True)
        self.detail.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.detail.setMaximumHeight(82)
        row.addWidget(self.detail, 1)
        self.change = Combo()
        self.change.activated.connect(self.switch)
        row.addWidget(self.change)
        self.direction = Combo()
        self.direction.activated.connect(self.choose)
        row.addWidget(self.direction)
        self.body.addLayout(row)
        row = QHBoxLayout()
        self.summary = label("", "badge", True)
        row.addWidget(self.summary, 1)
        self.reload = button(t("check_retry"), self.scan, symbol="refresh")
        row.addWidget(self.reload)
        self.cleanup = button(t("cleanup"), self.free_space)
        row.addWidget(self.cleanup)
        self.apply = button(t("confirm_jobs"), self.confirm, "primary")
        row.addWidget(self.apply)
        self.body.addLayout(row)
        self.decision = {}
        self.free = 0
        self.pc_free = None
        self.initial = True
        self.shortage = 0
        self.details()
        self.update_selection()
        self.scan()

    def scan(self):
        owner = self.owner
        root, token = self.root, self.token
        sources = tuple(owner.copies)
        lang, paths, overrides = owner.lang, self.paths, self.overrides.copy()
        covers = self.covers.copy()

        def prepare(cancel, report):
            from .window import index_card
            games, _ = index_card(root, token)
            rows = ops.prepare(root, token, games, sources, paths, overrides, lang, cancel, report, covers)
            destination = next((p for p in (self.vault, *self.vault.parents) if p.is_dir()), None)
            avail = shutil.disk_usage(destination).free if destination else None
            return rows, shutil.disk_usage(root).free, avail

        self.run(prepare, self.loaded)

    def loaded(self, result):
        jobs, self.free, self.pc_free = result
        previously_chosen = {job: action for job, action in self.selected()}
        if self.failed_only is not None:
            jobs = [j for j in jobs if (j.source or j.target) in self.failed_only]
        self.items = jobs
        self.tree.setEnabled(True)
        self.scope.setEnabled(True)
        self.decision.clear()
        self.tree.clear()
        counts = Counter(j.state for j in jobs)
        with QSignalBlocker(self.scope):
            self.scope.clear()
            self.scope.addItem(self.t("shelf_all") + f"  {len(jobs)}", "")
            for state, n in counts.items():
                self.scope.addItem(self.t(state) + f"  {n}", state)
        with QSignalBlocker(self.tree):
            rows = []
            for i, job in enumerate(jobs):
                item = QTreeWidgetItem([job.title, job.system, self.t(job.state), "", "—"])
                item.setData(0, Qt.UserRole, i)
                item.setToolTip(0, str(job.source or job.target))
                item.setForeground(2, QColor(MINT if job.safe or job.state == "equal" else "#ffc685"))
                flags = Qt.ItemIsEnabled | Qt.ItemIsSelectable
                if job.actions:
                    flags |= Qt.ItemIsUserCheckable
                    auto = self.initial and self.paths is not None and job.safe
                    self._set_action(item, i, job.actions[0] if auto else previously_chosen.get(job, ""))
                item.setFlags(flags)
                rows.append(item)
            self.tree.addTopLevelItems(rows)
        self.initial = False
        self.filter()
        self.update_selection()
        if jobs:
            self.tree.setCurrentItem(self.tree.topLevelItem(0))
        self.status.setText(self.t("free", n=pretty_size(self.free)) if jobs else self.t("empty"))

    def filter(self, *_):
        needle = self.query.text().casefold().strip()
        state = self.scope.currentData()
        for i, job in enumerate(self.items):
            self.tree.topLevelItem(i).setHidden(bool((state and job.state != state) or
                needle not in f"{job.title} {job.target} {job.system}".casefold()))

    def _set_action(self, item, i, action):
        job = self.items[i]
        item.setCheckState(0, Qt.Checked if action else Qt.Unchecked)
        if action:
            self.decision[i] = action
        else:
            self.decision.pop(i, None)
        if len(job.actions) > 1 or not item.text(3):
            item.setText(3, pretty_size(job.cost(action or job.actions[0])))
        item.setText(4, "SD → PC" if action == "backup" else "PC → SD" if action else "—")

    def mark(self, i, action):
        if not self.items[i].actions:
            return
        with QSignalBlocker(self.tree):
            self._set_action(self.tree.topLevelItem(i), i, action)

    def _mark_many(self, changes):
        if not changes:
            return
        # Blocking just the widget still leaves the view resizing columns on
        # every model change. Only cell values change, so notify one rectangle.
        model = self.tree.model()
        with QSignalBlocker(self.tree):
            with QSignalBlocker(model):
                for i, action in changes.items():
                    self._set_action(self.tree.topLevelItem(i), i, action)
            model.dataChanged.emit(model.index(min(changes), 0), model.index(max(changes), 4),
                                   [Qt.CheckStateRole, Qt.DisplayRole])
        self.update_selection()
        self.details()

    def suggest(self):
        if not self.tree.isEnabled():
            return
        self._mark_many({i: job.actions[0] for i, job in enumerate(self.items)
                         if i not in self.decision and job.safe and job.actions
                         and not self.tree.topLevelItem(i).isHidden()})

    def clear(self):
        self._mark_many(dict.fromkeys(self.decision, ""))

    def choose(self, *_):
        item = self.tree.currentItem()
        if item and self.tree.isEnabled():
            self.mark(item.data(0, Qt.UserRole), self.direction.currentData())
            self.update_selection()

    def switch(self, *_):
        item = self.tree.currentItem()
        if item and self.change.currentIndex():
            job = self.items[item.data(0, Qt.UserRole)]
            self.overrides[job.source] = self.change.currentText()
            self.scan()

    def describe(self, job):
        lines = [str(job.source or job.target)]
        if job.error:
            err = job.error
            reason = getattr(err, "reason", "")
            try:
                text = self.t("check_" + reason, system=job.system, name=job.target) if reason else (
                    self.t("err_" + getattr(err, "code", "io")))
            except KeyError:
                text = self.t("err_io")
            lines.append(text + "  " + str(getattr(err, "detail", "")))
        elif job.review:
            lines.append(self.t("check_" + job.review.reason))
        if job.backup:
            lines.append("PC   " + job.backup.created.replace("T", " ")[:19])
        if job.note:
            lines.append(job.note)
        return "\n".join(lines)

    def details(self, *_):
        item = self.tree.currentItem()
        self.change.hide()
        self.direction.hide()
        self.detail.clear()
        if not item:
            return
        i = item.data(0, Qt.UserRole)
        job = self.items[i]
        text = self.describe(job)
        self.detail.setText("\n".join(line[:112] for line in text.splitlines()[:3]))
        self.detail.setToolTip(text[:4000])
        if job.source:
            self.change.clear()
            self.change.addItems([self.t("choose_system")] + sorted(
                code for code, exts in self.owner.platforms.items() if tx._extension(job.source) in exts))
            self.change.setCurrentIndex(max(0, self.change.findText(job.system)))
            self.change.show()
        if job.actions:
            self.direction.clear()
            self.direction.addItem(self.t("skip"), "")
            for action in job.actions:
                self.direction.addItem(self.t(action), action)
            self.direction.setCurrentIndex(max(0, self.direction.findData(self.decision.get(i, ""))))
            self.direction.show()

    def selected(self):
        return [(self.items[i], a) for i, a in self.decision.items()]

    def update_selection(self, item=None, *_):
        if item is not None:
            i = item.data(0, Qt.UserRole)
            job = self.items[i]
            if job.actions:
                self.mark(i, self.decision.get(i, job.actions[0]) if item.checkState(0) == Qt.Checked else "")
                self.details()
        sd, pc_size, overlap = ops.preview(self.selected())
        self.shortage = max(0, sd + tx._SPACE_MARGIN - self.free) if sd else 0
        text = f"{len(self.decision)} / {len(self.items)}    ·    SD +{pretty_size(sd)}    ·    PC +{pretty_size(pc_size)}"
        if overlap:
            text += "    ·    " + self.t("conflict") + "   " + overlap[0]
        elif self.shortage:
            text += "    ·    " + self.t("check_space", need=pretty_size(sd + tx._SPACE_MARGIN),
                                         free=pretty_size(self.free))
        pc_short = bool(pc_size and self.pc_free is not None and pc_size + tx._SPACE_MARGIN > self.pc_free)
        if pc_short:
            text += "   ·   PC " + self.t("free", n=pretty_size(self.pc_free)) + "   " + self.t("err_space")
        self.summary.setText(text)
        self.cleanup.setVisible(bool(self.shortage))
        self.apply.setEnabled(bool(self.decision) and not self.shortage and not overlap and not pc_short)

    def free_space(self):
        from .storage import StorageDialog
        protected = set()
        for job, _ in self.selected():
            if job.game:
                protected.update(job.game.files)
            protected.update(name for name, _ in job.sizes)
            if job.review:
                for name, path, _ in job.review.files:
                    protected.add(name)
                    if path.is_relative_to(self.root):
                        protected.add(path.relative_to(self.root).as_posix())
        games = [e.game for e in self.owner.games]
        protected = {n.casefold() for n in protected}
        locked = [g for g in games if any(n.casefold() in protected for n in g.files)]
        dlg = StorageDialog(self.root, games, self.owner.lang, self.owner, needed=self.shortage,
                            favorites=[e.game for e in self.owner.games if e.starred], protected=locked)
        dlg.exec()
        if dlg.changed:
            self.changed = True
            self.scan()
        dlg.deleteLater()

    def confirm(self):
        selected = self.selected()
        if not selected:
            return
        t = self.t
        d = Panel(self, t("confirm_jobs"), 590)
        d.resize(730, 485)
        d.body.addWidget(label(self.summary.text(), "section", True))
        preview = QListWidget()
        for job, action in selected:
            preview.addItem(f"{t(action)}   ·   {job.target}    {pretty_size(job.cost(action))}")
            if job.review and not job.review.passed:
                preview.addItem("    " + t("check_" + job.review.reason))
            if job.note:
                for line in job.note.splitlines():
                    preview.addItem("    " + line)
        d.body.addWidget(preview, 1)
        if any(a == "restore" for j, a in selected):
            d.body.addWidget(label(t("replace"), "muted", True))
        d.body.addWidget(label(t("stay"), "badge", True))
        d.actions(t("proceed"))
        if d.exec():
            self.changed = True
            self.executing = selected
            self.run(partial(_apply_with_status, self.root, self.token, self.vault, selected,
                             self.owner.lang), self.completed, "working")

    def completed(self, result):
        done, failures, note = result
        if not failures:
            message(self, self.t("success"), note or self.t("updated"))
            self.accept()
            return
        self.failed_only = {job.source or job.target for job, _ in self.executing if job not in done}
        self.reload.setText(self.t("retry_failed"))
        self.clear()
        self.tree.setEnabled(False)
        self.scope.setEnabled(False)
        self.direction.hide()
        self.change.hide()
        self.apply.setEnabled(False)
        self.status.setText(f"{self.t('error')}   ·   {len(done)} / {len(self.executing)}")
        if note:
            self.status.setToolTip(escape(note))
        self.owner.failure(failures[0][1])
