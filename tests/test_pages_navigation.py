"""Keep the public entry point aligned with the authored wiki navigation."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/Herbertofury/Skyrim-Animation-Research"


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.ids = []
        self.main = None
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a":
            self.links.append(attrs["href"])
        if tag == "main":
            self.main = attrs


class NavigationTests(unittest.TestCase):
    def setUp(self):
        self.page = Page((ROOT / "docs/index.html").read_text(encoding="utf-8"))
        self.sidebar = (ROOT / "wiki/_Sidebar.md").read_text(encoding="utf-8")

    def test_all_authored_wiki_topics_are_direct_links(self):
        slugs = [entry.split("|")[-1] for entry in re.findall(r"^\s*-\s*\[\[([^\]]+)\]\]", self.sidebar, re.M)]
        self.assertTrue(slugs)
        self.assertEqual(len(slugs), len(set(slugs)))
        for slug in slugs:
            with self.subTest(topic=slug):
                self.assertTrue((ROOT / "wiki" / (slug + ".md")).is_file())
                self.assertEqual(self.page.links.count(REPO + "/wiki/" + slug), 1)
        direct = [link for link in self.page.links if link.startswith(REPO + "/wiki/")]
        self.assertEqual(Counter(direct), Counter(REPO + "/wiki/" + slug for slug in slugs))

    def test_canonical_sheet_and_existing_project_destinations(self):
        sheet = re.search(r"\[Sortable Research Sheet\]\(([^)]+)\)", self.sidebar)
        self.assertIsNotNone(sheet)
        self.assertEqual(self.page.links.count(sheet.group(1)), 1)
        for link in (REPO, REPO + "#readme", REPO + "/wiki", REPO + "/releases",
                     "https://github.com/Herbertofury"):
            self.assertIn(link, self.page.links)

    def test_fragment_navigation_targets_and_skip_focus(self):
        self.assertEqual(len(self.page.ids), len(set(self.page.ids)))
        for link in self.page.links:
            if link.startswith("#"):
                self.assertIn(link[1:], self.page.ids)
        self.assertIn("#main", self.page.links)
        self.assertIn("#research", self.page.links)
        self.assertEqual(self.page.main.get("id"), "main")
        self.assertEqual(self.page.main.get("tabindex"), "-1")

    def test_dated_review_links_keep_historical_catalog_context(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        catalog = (ROOT / "docs/TOOLS.md").read_text(encoding="utf-8")
        for name in ("2026-12-24-BLENDER-COMPATIBILITY.md",
                     "2026-12-24-RUNTIME-TOOL-RELEASES.md"):
            with self.subTest(review=name):
                self.assertTrue((ROOT / "docs" / name).is_file())
                self.assertIn("(docs/" + name + ")", readme)
                self.assertIn("(" + name + ")", catalog)
        self.assertIn("Historical August 21 catalog", catalog)
        self.assertIn("Pandora Behaviour Engine Plus 4.4.0-beta", catalog)
        self.assertIn("Open Animation Replacer 3.2.0", catalog)
        self.assertIn("Research snapshot:** 2026-08-21", readme)


if __name__ == "__main__":
    unittest.main()
