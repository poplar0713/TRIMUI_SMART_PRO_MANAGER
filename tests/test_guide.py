"""Exercise both guides offline, with no external documents or card."""
import os
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import Qt
from PySide6.QtTest import QTest

from main import application
from trimui.guide import BOOKS, Guide, _TEXT
from trimui.i18n import LANGUAGES
from trimui.manual import ORDER, manager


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
        self.assertEqual(len(manager.ORDER), 20)
        self.assertCountEqual(manager.ORDER, manager.DESTINATIONS)
        self.assertTrue(set(manager.ORDER).isdisjoint(ORDER))
        for strings in _TEXT.values():
            self.assertEqual(len(strings), len(LANGUAGES))
        for book in BOOKS.values():
            self.assertCountEqual(book.ORDER, book.TOPICS)
            self.check_translations(book)

    def check_translations(self, book):
        for topic, translations in book.TOPICS.items():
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
        for tab, book in BOOKS.items():
            self.guide.tabs[tab].click()
            self.check_pages(tab, book)

    def check_pages(self, tab, book):
        g = self.guide
        for lang in LANGUAGES:
            g.set_language(lang)
            for key in book.ORDER:
                with self.subTest(lang=lang, topic=key):
                    g.select_topic(key)
                    for _ in range(5):
                        self.app.processEvents()
                    self.assertEqual(g.contents.currentItem().data(Qt.UserRole), key)
                    self.assertEqual(g.current, key)
                    self.assertIn(book.TOPICS[key][lang][0], g.contents.currentItem().text())
                    self.assertEqual(g.scroll.verticalScrollBar().value(), 0)
                    self.assertEqual(g.controls.isVisible(), key == "keys")
                    self.assertEqual(g.jump.isVisible(), tab == "app")
                    if tab == "app":
                        self.assertLessEqual(g.jump.geometry().bottom(), g.article.height())
                        self.assertTrue(g.jump.accessibleName())
                    self.assertEqual(g.scroll.horizontalScrollBar().maximum(), 0)
                    for line in (g.intro, g.title, g.tip, *(s for _, head, body in g.steps for s in (head, body))):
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
        self.assertEqual(g.title.text(), BOOKS["console"].TOPICS["usb"]["es"][0])
        g.search.setText("[.<no match>]")
        self.assertTrue(g.blank.isVisible())
        g.reset.click()
        self.assertTrue(g.page.isVisible())
        self.assertEqual(g.current, "usb")
        self.assertEqual(g.matches, list(ORDER))

    def test_independent_topics_search_and_language(self):
        g = self.guide
        g.search.setText("MENU")
        g.select_topic("keys")
        g.controls.select("START")
        g.tabs["app"].click()
        self.assertEqual(g.book, "app")
        self.assertEqual(g.current, "workspace")
        self.assertEqual(g.matches, list(manager.ORDER))
        self.assertEqual(g.search.text(), "")
        g.search.setText("백업")
        g.select_topic("free_space")
        results = list(g.matches)
        self.assertIn("<span", g.title.text())
        self.assertTrue(set(results) <= set(manager.ORDER))
        g.tabs["console"].click()
        self.assertTrue(g.tabs["console"].isChecked())
        self.assertFalse(g.tabs["app"].isChecked())
        self.assertEqual(g.search.text(), "MENU")
        self.assertEqual(g.controls.current, "START")
        self.assertEqual(g.current, "keys")
        g.tabs["app"].click()
        self.assertEqual(g.matches, results)
        self.assertEqual(g.current, "free_space")
        self.assertEqual(g.search.text(), "백업")
        g.set_language("ja")
        self.assertEqual(g.search.text(), "")
        self.assertEqual(g.title.text(), manager.TOPICS["free_space"]["ja"][0])
        g.tabs["console"].click()
        self.assertEqual(g.current, "keys")
        self.assertEqual(g.search.text(), "")
        self.assertEqual(g.matches, list(ORDER))

    def test_empty_search_and_scroll_are_scoped_to_one_guide(self):
        g = self.guide
        g.select_topic("keys")
        for _ in range(4):
            self.app.processEvents()
        bar = g.scroll.verticalScrollBar()
        bar.setValue(bar.maximum())
        position = bar.value()
        self.assertGreater(position, 0)
        g.tabs["app"].click()
        g.search.setText("nonexistent-question")
        self.assertTrue(g.blank.isVisible())
        g.tabs["console"].click()
        for _ in range(4):
            self.app.processEvents()
        self.assertTrue(g.page.isVisible())
        self.assertEqual(bar.value(), position)
        g.tabs["app"].click()
        self.assertTrue(g.blank.isVisible())
        g.reset.click()
        self.assertEqual(g.matches, list(manager.ORDER))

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
        self.assertEqual(len(descriptions), len(LANGUAGES))
        self.assertEqual(g.controls.current, "START")
        g.set_language("ko")
        self.assertEqual(g.controls.current, "START")
        self.assertIn("격자", g.controls.description.text())
