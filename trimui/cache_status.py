"""Read-only registration checks for card scans and completed copies."""
from collections import defaultdict
from pathlib import PurePosixPath

from . import cache_repair, library, transfer
from .cache_text import cache_text
from .i18n import translator
from .list_text import list_text


def inspect_games(root, token, games):
    systems = defaultdict(list)
    for game in games:
        if game.system != "BEST":
            systems[game.system].append(game)
    return {code: cache_repair.inspect(root, token, code, group)
            for code, group in systems.items()}


def after_copy(root, token, targets, lang):
    """Report registration separately from the completed transfer, even if disconnected."""
    games = [library.Game(PurePosixPath(rom).stem, code, rom, None, (rom,), (), 0, False)
             for code, rom in dict.fromkeys(targets) if code != "BEST"]
    if not games:
        return ""
    try:
        reports = inspect_games(root, token, games)
    except (transfer.TransferError, OSError):
        return translator(lang)("err_card")
    missing = [g for report in reports.values() for g in report.missing]
    unverified = [code for code, report in reports.items()
                  if report.status != "ok" or report.unsupported]
    lines = []
    if missing:
        arrow = " ← " if lang == "ar" else " → "
        lines.append(cache_text(lang, "missing", n=len(missing)))
        lines.extend(g.rom for g in missing[:3])
        lines.append(arrow.join((translator(lang)("toolbox"), list_text(lang, "title"),
                                 cache_text(lang, "tab"))))
    if unverified:
        lines.append(" · ".join(unverified) + "\n" + cache_text(lang, "manual"))
    return "\n".join(lines) or cache_text(lang, "registered")
