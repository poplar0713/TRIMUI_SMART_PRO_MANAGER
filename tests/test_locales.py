"""Ensure offline translation files match the built-in strings and both guides."""
from string import Formatter
import unittest

from trimui import art_text, controls, device_text, guide, i18n, manual, platforms, storage_text
from trimui.translations import PACKS


class LocaleTests(unittest.TestCase):
    def test_language_picker_and_offline_packs(self):
        self.assertEqual(tuple(i18n.LANGUAGES),
                         ("ko", "en", "zh", "ja", "es", "ru", "pt", "vi", "th",
                          "ar", "fr", "de", "cs"))
        self.assertEqual(tuple(PACKS), tuple(i18n.LANGUAGES)[5:])
        for lang, pack in PACKS.items():
            with self.subTest(lang=lang):
                self.assertCountEqual(pack["handheld"], manual.ORDER)
                self.assertCountEqual(pack["manager"], manual.manager.ORDER)
                self.assertCountEqual(pack["platforms"], [*platforms._GUIDES, "OTHER"])

    def test_packs_preserve_message_ids_and_format_fields(self):
        def fields(text):
            return sorted((key, spec, conversion) for _, key, spec, conversion
                          in Formatter().parse(text) if key is not None)

        for section, table in (("common", i18n.TEXT), ("guide", guide._TEXT),
                               ("controls", controls._ACTIONS), ("art", art_text.TEXT),
                               ("device", device_text.TEXT), ("storage", storage_text.TEXT)):
            for lang, pack in PACKS.items():
                with self.subTest(lang=lang, section=section):
                    self.assertCountEqual(pack[section], table)
                    column = tuple(i18n.LANGUAGES).index(lang)
                    for key, text in pack[section].items():
                        self.assertTrue(text.strip(), key)
                        self.assertEqual(text, table[key][column], key)
                        self.assertEqual(fields(text), fields(table[key][1]), key)
