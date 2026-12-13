"""The offline guide covers every known library platform in each UI language."""
import unittest

from trimui.i18n import LANGUAGES
from trimui.library import _FORMATS
from trimui.platforms import describe, known


class PlatformGuideTests(unittest.TestCase):
    def test_every_group_has_localized_guidance(self):
        for code in (*_FORMATS, "BEST"):
            with self.subTest(code=code):
                self.assertTrue(known(code))
                notes = set()
                for lang in LANGUAGES:
                    title, note = describe(code, lang)
                    self.assertTrue(title.strip() and note.strip())
                    self.assertLessEqual(len(title), 24)
                    self.assertNotEqual(note, describe("CUSTOM", lang)[1])
                    notes.add(note)
                self.assertEqual(len(notes), len(LANGUAGES))

    def test_card_and_regional_names_share_a_guide(self):
        for alias, code in (("PPSSPP", "PSP"), ("WSC", "WS"), ("snes", "SFC"),
                            ("NES", "FC"), ("Mega Drive", "MD"), ("mame_2003-plus", "MAME2003PLUS"),
                            (" CPS-2 ", "CPS2"), ("PSX", "PS")):
            with self.subTest(alias=alias):
                self.assertTrue(known(alias))
                self.assertEqual(describe(alias, "ko"), describe(code, "ko"))

    def test_collections_unknown_systems_and_unknown_language(self):
        for lang in LANGUAGES:
            self.assertIn("Best", describe("BEST", lang)[1])
            self.assertFalse(known("PS42"))
            self.assertEqual(describe("PS42", lang), describe("", lang))
            self.assertNotEqual(describe("PS42", lang), describe("PS", lang))
        self.assertEqual(describe("GBA", "unknown"), describe("GBA", "en"))
