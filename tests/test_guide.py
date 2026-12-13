"""Exercise both guides offline, with no external documents or card."""
import os
from pathlib import Path
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import Qt
from PySide6.QtTest import QTest

from main import application
from trimui.guide import BOOKS, Guide, _TEXT
from trimui.guide_images import Example, ImageViewer, bundled_paths, examples
from trimui.i18n import LANGUAGES
from trimui.library_text import language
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
        self.assertEqual(len(manager.ORDER), 22)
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

    def test_folder_and_sync_help_tracks_the_current_controls(self):
        controls = {
            "library_folders": ("pc_library", "manage_folders", "folder", "default_vault", "save_folders",
                                "change", "add_files", "add_folder", "unlink", "pc_games", "open", "cancel"),
            "sync_games": ("select_safe", "sync", "card", "pc", "clear_all", "backup", "install",
                           "restore", "different", "skip", "confirm_jobs", "proceed"),
        }
        g = self.guide
        g.tabs["app"].click()
        for lang in LANGUAGES:
            t = language(lang)
            g.set_language(lang)
            for topic, keys in controls.items():
                with self.subTest(lang=lang, topic=topic):
                    title, intro, steps, tip = manager.TOPICS[topic][lang]
                    body = " ".join((title, intro, *(part for step in steps for part in step), tip))
                    self.assertNotIn("{", body)
                    for key in keys:
                        self.assertIn(t(key), body)
                    if topic == "sync_games":
                        self.assertIn("SD → PC", body)
                        self.assertIn("PC → SD", body)
            for label, topic in (("manage_folders", "library_folders"), ("select_safe", "sync_games"),
                                 ("different", "sync_games")):
                with self.subTest(lang=lang, label=label):
                    g.search.setText(t(label))
                    self.assertIn(topic, g.matches)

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
                    self.assertTrue(g.images_ready())
                    for preview in g.images:
                        if not preview.isVisible():
                            self.assertTrue(preview.pixmap.isNull())
                            continue
                        self.assertEqual(preview.example.lang, lang)
                        self.assertIn(g.t("view_image"), preview.accessibleName())
                        self.assertGreater(preview.width(), 200)
                        self.assertFalse(preview.grab().isNull())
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

    def test_guide_samples_are_localized_and_packaged_without_recursive_captures(self):
        paths = set(bundled_paths())
        self.assertTrue(paths)
        self.assertFalse(any(path.name.endswith("-guide.png") for path in paths))
        for lang in LANGUAGES:
            for tab, book in BOOKS.items():
                for topic in book.ORDER:
                    with self.subTest(lang=lang, topic=topic):
                        samples = examples(tab, lang, topic)
                        self.assertTrue(samples)
                        self.assertEqual(samples.keys(), examples(tab, "ko", topic).keys())
                        for number, sample in samples.items():
                            self.assertIn(number, range(1, len(book.TOPICS[topic][lang][2]) + 1))
                            if tab == "console":
                                self.assertIsNone(sample.focus)
                                continue
                            self.assertIn(sample.source, paths)
                            self.assertTrue(sample.source.name.startswith(lang + "-"))
                            x, y, width, height = sample.focus
                            self.assertTrue(0 <= x < x + width <= 1)
                            self.assertTrue(0 <= y < y + height <= 1)

    def test_previews_enlarge_without_starting_an_action(self):
        g = self.guide
        jumps = []
        g.open_screen.connect(jumps.append)
        g.switch_book("app", topic="sync_games")
        self.app.processEvents()
        preview = g.images[0]
        self.assertEqual(preview.example.source.name, "ko-sync.png")
        self.assertEqual(g.images[4].example.source.name, "ko-sync-confirm.png")
        QTest.mouseClick(preview, Qt.LeftButton)
        self.app.processEvents()
        viewer = preview.findChild(ImageViewer)
        self.assertIsNotNone(viewer)
        self.assertTrue(viewer.isVisible())
        self.assertTrue(viewer.canvas.marked)
        viewer.mark.click()
        self.assertFalse(viewer.canvas.marked)
        viewer.resize(560, 360)
        self.app.processEvents()
        self.assertEqual(viewer.canvas.verticalScrollBar().maximum(), 0)
        viewer.percent.click()
        self.assertAlmostEqual(viewer.canvas.transform().m11(), 1)
        viewer.larger.click()
        self.assertGreater(viewer.canvas.transform().m11(), 1)
        self.assertGreater(viewer.canvas.horizontalScrollBar().maximum(), 0)
        viewer.smaller.click()
        viewer.fit_button.click()
        self.app.processEvents()
        self.assertEqual(viewer.canvas.horizontalScrollBar().maximum(), 0)
        QTest.keyClick(viewer, Qt.Key_Escape)
        self.app.processEvents()
        self.assertEqual(g.current, "sync_games")
        self.assertEqual(jumps, [])

    def test_rtl_preview_diagram_and_missing_file(self):
        g = self.guide
        g.switch_book("app", topic="library_folders")
        g.set_language("ar")
        preview = g.images[0]
        self.assertEqual(preview.example.source.name, "ar-folders.png")
        self.assertLess(preview.example.focus[0], .5)
        preview.set_example(Example("ar", Path("missing-example.png")), "test")
        self.assertTrue(preview.isHidden())
        self.assertFalse(g.images_ready())
        self.assertTrue(g.steps[0][2].text())
        g.switch_book("console", topic="usb")
        self.assertTrue(g.images_ready())
        QTest.keyClick(preview, Qt.Key_Return)
        self.app.processEvents()
        viewer = preview.findChild(ImageViewer)
        self.assertTrue(viewer.isRightToLeft())
        self.assertFalse(viewer.canvas.isRightToLeft())
        self.assertFalse(viewer.canvas.marked)
        viewer.reject()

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
