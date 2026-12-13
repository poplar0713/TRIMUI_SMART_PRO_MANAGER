"""Launch lower bounds computed from synthetic snapshots on the PC."""
from dataclasses import replace
from datetime import datetime
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from trimui.activity import Activity, Record
from trimui.library import Game
from trimui.observations import estimate, observe


def game(name):
    rom = f"Roms/GBA/{name}.gba"
    return Game(name, "GBA", rom, None, (rom,), (), 16, True)


A, B, C = map(game, ("Amber", "Blue", "Coral"))


def snapshot(order=(), seconds=None):
    records = tuple(Record(g, seconds=seconds if g == A else None, launches=order.count(g))
                    for g in (A, B, C))
    return Activity(records, stock_order=tuple(g.rom for g in order))


class Observations(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = Path(tmp.name) / "local"

    def read(self, activity, token=((100, 5, 7), (100, 23, 8))):
        return observe(activity, self.store, token)

    def test_baseline_without_inventing_launches_from_file_dates(self):
        history = Activity((Record(A, recent_rank=0, source="ppsspp"),
                            Record(B, launches=2, seconds=123),
                            Record(C, added=datetime(2025, 5, 6))))
        self.assertEqual(estimate(history), {A.rom: 1, B.rom: 2})
        self.assertEqual(self.read(history), estimate(history))
        self.assertEqual(self.read(history), estimate(history))
        self.assertEqual(self.read(snapshot(), ((99, 5, 7),)), {})
        data = next(self.store.glob("*.json")).read_text("ascii")
        for name in ("Amber", "Blue", "Roms", "GBA", "ppsspp"):
            self.assertNotIn(name.casefold(), data.casefold())

    def test_multiple_sources_and_delayed_updates_never_sum(self):
        self.assertEqual(self.read(snapshot((A, B), 60))[A.rom], 1)
        self.assertEqual(self.read(snapshot((A, A, B), 90))[A.rom], 2)
        self.assertEqual(self.read(snapshot((A, A, B), 90))[A.rom], 2)
        self.assertEqual(self.read(snapshot((A, A, A, B), 90))[A.rom], 3)
        self.assertEqual(self.read(snapshot((A, A, A, B), 120))[A.rom], 3)
        self.assertEqual(self.read(snapshot((A, A, A, B), 130))[A.rom], 4)
        for value in (None, 20, 130):
            self.assertEqual(self.read(snapshot(seconds=value))[A.rom], 4)

    def test_stock_overlap_and_ambiguous_changes(self):
        self.read(snapshot((A, B, C)))
        for order in ((B, C, A), (B, C), (), (A, B, C)):
            self.assertEqual(self.read(snapshot(order)), {A.rom: 1, B.rom: 1, C.rom: 1})
        self.assertEqual(self.read(snapshot((A, A, B)))[A.rom], 2)
        self.assertEqual(self.read(snapshot((C, A, A)))[C.rom], 2)

    def test_unique_move_to_front_per_emulator_is_counted_once(self):
        first = (A.rom, B.rom, C.rom)
        second = (B.rom, A.rom, C.rom)
        before = replace(snapshot((A, B, C)), retroarch_order=first, ppsspp_order=first)
        self.assertEqual(self.read(before)[B.rom], 1)
        moved = replace(before, ppsspp_order=second)
        self.assertEqual(self.read(moved)[B.rom], 2)
        self.assertEqual(self.read(replace(moved, ppsspp_order=()))[B.rom], 2)
        self.assertEqual(self.read(moved)[B.rom], 2)
        delayed = replace(moved, stock_order=second, retroarch_order=second)
        self.assertEqual(self.read(delayed), {A.rom: 1, B.rom: 2, C.rom: 1})
        self.assertEqual(self.read(replace(delayed, retroarch_order=first))[A.rom], 2)

    def test_a_zero_second_runtime_is_distinct_from_an_absent_log(self):
        self.assertEqual(self.read(snapshot()), {})
        self.assertEqual(self.read(snapshot(seconds=0)), {A.rom: 1})
        self.assertEqual(self.read(snapshot(seconds=1)), {A.rom: 2})

    def test_archived_games_disappear_without_erasing_observations(self):
        before = snapshot((A, A, B), 60)
        counts = self.read(before)
        removed = replace(before, records=before.records[1:])
        self.assertEqual(self.read(removed), {B.rom: 1})
        self.assertEqual(self.read(before), counts)

    def test_recover_bad_state_and_leave_old_file_on_publish_failure(self):
        activity = snapshot((A,), 25)
        self.read(activity)
        file, = self.store.iterdir()
        for bad in ("{", '["oops"]', '{"version":1,"games":{},"recent":[null]}'):
            file.write_text(bad)
            self.assertEqual(self.read(activity), {A.rom: 1})
        original = file.read_bytes()
        with patch("trimui.observations.os.replace", side_effect=PermissionError()):
            with self.assertRaises(PermissionError):
                self.read(snapshot((A,), 30))
        self.assertEqual(list(self.store.iterdir()), [file])
        self.assertEqual(file.read_bytes(), original)
        self.assertEqual(self.read(snapshot((A,), 30)), {A.rom: 2})
