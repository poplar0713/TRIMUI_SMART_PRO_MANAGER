"""Exercise the native handbook offline, with no external documents or card."""
import os
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import Qt
from PySide6.QtTest import QTest

from main import application
from trimui.guide import Guide, _TEXT
from trimui.i18n import LANGUAGES
from trimui.manual import ORDER, TOPICS


class GuideTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = application()

    def setUp(self):
        self.guide = Guide("ko")
        self.guide.setAttribute(Qt.WA_DontShowOnScreen)
        self.guide.resize(695, 560)
        self.guide.show()
        self.addCleanup(self.guide.close)
        self.app.processEvents()

    def test_complete_translations_and_steps(self):
        self.assertEqual(len(ORDER), 19)
        self.assertCountEqual(ORDER, TOPICS)
        for strings in _TEXT.values():
            self.assertEqual(len(strings), len(LANGUAGES))
        for topic, translations in TOPICS.items():
            self.assertCountEqual(translations, LANGUAGES)
            self.assertEqual(len({v[1] for v in translations.values()}), len(LANGUAGES))
            for lang, (title, intro, steps, tip) in translations.items():
                with self.subTest(topic=topic, lang=lang):
                    self.assertEqual(len(steps), len(translations["ko"][2]))
                    self.assertGreaterEqual(len(steps), 3)
                    for text in (title, intro, *[p for row in steps for p in row], tip):
                        self.assertTrue(text.strip())
                        self.assertNotIn("PDF", text)

    def test_every_topic_is_readable_at_minimum_size(self):
        g = self.guide
        for lang in LANGUAGES:
            g.set_language(lang)
            for key in ORDER:
                with self.subTest(lang=lang, topic=key):
                    g.select_topic(key)
                    for _ in range(5):
                        self.app.processEvents()
                    self.assertEqual(g.contents.currentItem().data(Qt.UserRole), key)
                    self.assertEqual(g.current, key)
                    self.assertIn(TOPICS[key][lang][0], g.contents.currentItem().text())
                    self.assertEqual(g.scroll.verticalScrollBar().value(), 0)
                    self.assertEqual(g.controls.isVisible(), key == "keys")
                    self.assertEqual(g.scroll.horizontalScrollBar().maximum(), 0)
                    for line in (g.intro, g.title, g.tip, *(body for _, _, body in g.steps)):
                        if line.isVisible():
                            self.assertGreaterEqual(line.height() + 2, line.heightForWidth(line.width()))
                    self.assertLessEqual(g.tip.geometry().bottom(), g.article.height())

    def test_search_move_clear_and_translation(self):
        g = self.guide
        self.assertFalse(g.previous.isEnabled())
        g.next.click()
        self.assertEqual(g.current, "keys")
        g.previous.click()
        self.assertEqual(g.current, "start")
        g.search.setText("uSb")
        self.assertIn("usb", g.matches)
        self.assertIn("keys", g.matches)
        g.next.click()
        self.assertEqual(g.current, "usb")
        self.assertIn("<span", g.steps[0][2].text())
        g.search.setText("usb storage")
        self.assertEqual(g.matches, ["usb"])
        self.assertFalse(g.next.isEnabled())
        g.set_language("es")
        self.assertEqual(g.current, "usb")
        self.assertEqual(g.search.text(), "")
        self.assertEqual(g.title.text(), TOPICS["usb"]["es"][0])
        g.search.setText("[.<no match>]")
        self.assertTrue(g.blank.isVisible())
        g.reset.click()
        self.assertTrue(g.page.isVisible())
        self.assertEqual(g.current, "usb")
        self.assertEqual(g.matches, list(ORDER))

    def test_diagram_changes_with_language_and_button(self):
        g = self.guide
        g.select_topic("keys")
        self.app.processEvents()
        self.assertEqual(g.controls.width(), min(g.controls.maximumWidth(), g.article.width() - 36))
        descriptions = set()
        for lang in LANGUAGES:
            g.set_language(lang)
            for button, action, _, _ in g.controls.keys:
                QTest.mouseClick(button, Qt.LeftButton)
                self.assertEqual(g.controls.name.text(), action)
                self.assertTrue(button.isChecked())
                text = g.controls.description
                self.assertGreaterEqual(text.height() + 2, text.heightForWidth(text.width()))
            descriptions.add(g.controls.description.text())
        self.assertEqual(len(descriptions), 5)
        self.assertEqual(g.controls.current, "START")
        g.set_language("ko")
        self.assertEqual(g.controls.current, "START")
        self.assertIn("격자", g.controls.description.text())
