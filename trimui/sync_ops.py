"""One review model for batch installs and two-way, explicitly selected transfers."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from . import library, transfer as tx
from .pc_library import checkpoint, digest, expand, find_cover, guess


@dataclass(frozen=True)
class Job:
    title: str
    system: str
    state: str
    target: str
    actions: tuple[str, ...] = ()
    game: library.Game | None = None
    backup: tx.Backup | None = None
    review: tx.Review | None = None
    source: Path | None = None
    cover: Path | None = None
    sizes: tuple[tuple[str, int], ...] = ()
    snapshot: tuple = ()
    note: str = ""
    error: Exception | None = None

    def cost(self, action):
        if action == "backup":
            return self.game.size
        return sum(size for _, size in self.sizes)

    @property
    def safe(self):
        return self.state in ("pc", "card") and (not self.review or self.review.passed)


def _backup_job(root, item, game, cancel):
    saved, hashes = tx._read(item.folder)
    if saved != item:
        raise tx.TransferError("changed", item.folder)
    expected = item.game
    snapshot, sizes, details = [], [], []
    conflict = False
    changed_save = False
    extras = set(game.files) - set(expected.files) if game else set()
    for name in expected.files:
        checkpoint(cancel)
        src = tx._path(saved.root, name)
        if not src.is_file() or digest(src, cancel) != hashes[name]:
            raise tx.TransferError("corrupt", name)
        path = tx._path(root, name)
        actual = digest(path, cancel) if path.exists() else None
        snapshot.append((name, hashes[name], actual))
        if actual == hashes[name]:
            continue
        if actual is not None and name in expected.shared and name in expected.saves:
            continue
        if actual is not None and (name not in expected.saves or not game
                                   or name not in game.saves or name in game.shared):
            conflict = True
        if name in expected.saves:
            changed_save = True
        sizes.append((name, src.stat().st_size))
        details.append(name)
    for name in sorted(extras):
        snapshot.append((name, None, digest(tx._path(root, name), cancel)))
        details.append(name)
        if name in game.saves:
            changed_save = True
    state = ("conflict" if conflict else "pc" if not game else "different" if changed_save
             else "files_changed" if sizes or extras else "equal")
    if state == "pc":
        try:
            allowed, _, folder, config = library.install_target(root, expected.system)
            if tx._extension(Path(expected.rom)) not in allowed or not tx.launcher_present(root, folder, config):
                state = "review"
        except ValueError:
            state = "review"
    actions = []
    if game and state != "equal":
        actions.append("backup")
    if sizes and not conflict:
        actions.append("restore")
    return Job(expected.title, expected.system, state, expected.rom, tuple(actions), game, item,
               sizes=tuple(sizes), snapshot=tuple(snapshot), note="\n".join(details))


def _raw_job(root, token, path, cover, formats, preferred, cancel, layouts, lang):
    from .identify import identify
    from .bios import summary, needs_review
    match = identify(path, cancel=cancel)
    code = guess(path, formats, preferred)
    title = path.stem
    if match and not match.ambiguous:
        title = match.title + (f" · {match.region}" if match.region else "")
        if not preferred and match.system in formats and tx._extension(path) in formats[match.system]:
            code = match.system
    if not code:
        return Job(title, "?", "choose_system", path.name, source=path, cover=cover)
    target = f"Roms/{code}/{path.name}"
    try:
        review, files = tx._plan_install(root, token, code, path, cover, cancel,
                                         check_space=False, layout=layouts.get(code))
    except tx.InstallError as exc:
        if exc.reason == "duplicate":
            return Job(title, code, "equal", target, source=path, cover=cover)
        raise
    sizes = tuple((n, p.stat().st_size) for n, p in files.items() if not tx._path(root, n).exists())
    hint = summary(root, code, lang, path)
    uncertain = match and (match.ambiguous or not match.strong or match.system.casefold() != code.casefold())
    state = "pc" if review.passed and not uncertain and not needs_review(hint, lang) else "review"
    return Job(title, code, state, target, ("install",), review=review,
               source=path, cover=cover, sizes=sizes, note=hint)


def prepare(root, token, entries, copies, paths, overrides, lang, cancel, report, covers=None):
    """Read-only. A batch passes paths; sync passes None to compare the library."""
    tx._check(root, token)
    layouts = {k: (exts, art, folder, cfg)
               for k, exts, art, folder, cfg in library._system_layouts(root)}
    formats = {k: data[0] for k, data in layouts.items()}
    installed = {e.game.rom.casefold(): e.game for e in entries}
    batch = paths is not None
    sources, latest = {}, {}
    if batch:
        sources = {p: ((covers or {}).get(p) or find_cover(p), "") for p in expand(paths, cancel)}
    else:
        # The newest complete version is the proposed source. Older versions
        # stay individually accessible from the library.
        for entry in copies:
            if entry.backup:
                key = entry.game.rom.casefold()
                if key not in latest or (latest[key].recovery and not entry.backup.recovery):
                    latest[key] = entry.backup
            elif entry.source:
                sources[entry.source] = (entry.cover, entry.game.system if entry.game.system != "?" else "")
    jobs = []
    total = len(latest) + len(sources)
    for key, saved in latest.items():
        checkpoint(cancel)
        game = installed.pop(key, None)
        try:
            job = _backup_job(root, saved, game, cancel)
        except InterruptedError:
            raise
        except (OSError, tx.TransferError) as exc:
            job = Job(saved.game.title, saved.game.system, "broken", saved.game.rom,
                      ("backup",) if game else (), game, error=exc)
        jobs.append(job)
        report(len(jobs), total)
    for path, (cover, default) in sources.items():
        checkpoint(cancel)
        preferred = overrides.get(path, default)
        try:
            job = _raw_job(root, token, path, cover, formats, preferred, cancel, layouts, lang)
        except InterruptedError:
            raise
        except (OSError, tx.TransferError, ValueError) as exc:
            code = guess(path, formats, preferred) or "?"
            job = Job(path.stem, code, "blocked", f"Roms/{code}/{path.name}",
                      source=path, cover=cover, error=exc)
        key = job.target.casefold()
        if not batch and job.state == "equal" and key in latest:
            report(len(jobs) + 1, total)
            continue
        if not batch and job.state == "equal" and key in installed:
            game = installed.pop(key)
            # A registered ROM by itself is not a verified backup of the saves.
            job = Job(game.title, game.system, "linked", game.rom, ("backup",), game)
        jobs.append(job)
        report(len(jobs), total)
    if not batch:
        jobs += [Job(g.title, g.system, "card", g.rom, ("backup",), g) for g in installed.values()]
    tx._check(root, token)
    return jobs


def preview(selected):
    """Detect overlapping destinations before any file is written."""
    targets = set()
    required = pc_bytes = 0
    duplicates = []
    for job, action in selected:
        if action not in job.actions:
            raise tx.TransferError("unsafe")
        if action == "backup":
            pc_bytes += job.cost(action)
            continue
        if action == "restore" and job.game and any(
                actual and actual != wanted and wanted and name in job.game.saves and name not in job.game.shared
                for name, wanted, actual in job.snapshot):
            pc_bytes += job.game.size
        for name, size in job.sizes:
            key = name.casefold()
            if key in targets:
                duplicates.append(name)
            targets.add(key)
            required += size
    return required, pc_bytes, duplicates


def apply(root, token, vault, selected, cancel, report):
    """One verified transaction per game. Never remove an installed game here."""
    if preview(selected)[2]:
        raise tx.TransferError("conflict")
    completed, failed = [], []
    batch_index = None
    bulk = sum(action == "backup" for _, action in selected) > 1
    for i, (job, action) in enumerate(selected):
        if cancel.is_set():
            break
        try:
            tx._check(root, token)
            def progress(done, total):
                report(i * 1000 + int(1000 * done / max(1, total)), len(selected) * 1000)
            if action == "install":
                batch_index = None
                tx.install(root, job.system, job.source, job.cover, progress, reviewed=job.review)
            else:
                if job.backup:
                    fresh = _backup_job(root, job.backup, job.game, cancel)
                    if fresh != job:
                        raise tx.TransferError("changed", job.target)
                if action == "backup":
                    if bulk and (batch_index is None or i % 64 == 0):
                        batch_index = {g.rom: g for g in library.scan(root)}
                        tx._check(root, token)
                    tx.backup(root, vault, job.game, progress=progress,
                              reuse=job.backup, expected_token=token, batch_index=batch_index)
                elif action == "restore":
                    batch_index = None
                    tx.restore(root, job.backup, progress=progress, overwrite_saves=True,
                               keep_shared_saves=True, expected_token=token)
                else:
                    raise tx.TransferError("unsafe")
            completed.append(job)
            report((i + 1) * 1000, len(selected) * 1000)
        except InterruptedError:
            break
        except (tx.TransferError, OSError) as exc:
            failed.append((job, exc))
            if getattr(exc, "code", "") in {"card", "partial", "space"}:
                break
    return completed, failed
