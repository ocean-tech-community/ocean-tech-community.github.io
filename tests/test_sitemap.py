"""Vérifie les dates du sitemap avec une horloge et des contenus contrôlés."""

import shutil
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
BASE = "https://example.org"


class SitemapTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in (
            "agenda.html", "event-ended.html", "sitemap-lastmod.html",
            "sitemap-archive-date.html", "sitemap-newer.html",
        ):
            target = self.root / "layouts/partials" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / "layouts/partials" / name, target)
        target = self.root / "layouts/_default/sitemap.xml"
        target.parent.mkdir(parents=True)
        shutil.copy(ROOT / "layouts/_default/sitemap.xml", target)
        self.write("hugo.yaml", """baseURL: https://example.org/
timeZone: Europe/Paris
frontmatter:
  lastmod: [lastmod, ":git"]
""")
        for layout in ("index.html", "_default/list.html", "_default/single.html"):
            self.write("layouts/" + layout, "Page")
        self.write("content/agenda.md", "---\ntitle: Agenda\nlastmod: 2026-04-01\n---\n")
        self.write("content/evenements/_index.md", "---\ntitle: Formats\nlastmod: 2026-04-01\n---\n")
        self.write("content/sans-date.md", "---\ntitle: Sans date\n---\n")
        self.write("content/articles/article.md", """---
title: Article
date: 2026-03-01
lastmod: 2026-03-03
---
""")
        self.event("premier", "2026-04-04", "2026-04-01")
        self.event("suivant", "2026-04-08", "2026-04-02")

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def event(self, name, day, modified):
        self.write(f"content/evenements/{name}.md", f"""---
title: {name}
date: 2026-03-01
lastmod: {modified}
event:
  type: talk
  startDate: "{day}T18:00:00+02:00"
  endDate: "{day}T22:00:00+02:00"
---
""")

    def build(self, day):
        output = self.root / "output"
        subprocess.run(
            ["hugo", "--quiet", "--minify", "--environment", "production",
             "--clock", f"{day}T12:00:00+02:00", "--destination", str(output)],
            cwd=self.root, check=True, capture_output=True, text=True,
        )
        entries = ET.parse(output / "sitemap.xml").getroot()
        result = {}
        for entry in entries:
            url = entry.findtext("s:loc", namespaces=NS)
            self.assertTrue(url.startswith(BASE + "/"))
            self.assertNotIn(url, result)
            self.assertTrue((output / url.removeprefix(BASE + "/") / "index.html").is_file())
            result[url.removeprefix(BASE)] = entry.findtext("s:lastmod", namespaces=NS)
        return result

    def test_stability_and_archive(self):
        before = self.build("2026-04-03")
        self.assertEqual(before, self.build("2026-04-04"))
        self.assertIsNone(before["/sans-date/"])
        self.assertEqual(before["/articles/article/"], "2026-03-03T00:00:00+01:00")
        self.assertEqual(before["/"], "2026-04-01T00:00:00+02:00")
        self.assertEqual(before["/agenda/"], "2026-04-02T00:00:00+02:00")
        after = self.build("2026-04-05")
        self.assertEqual(before.keys(), after.keys())
        for path in ("/", "/agenda/", "/evenements/", "/evenements/premier/"):
            self.assertEqual(after[path], "2026-04-05T00:00:00+02:00")
        self.assertEqual(after, self.build("2026-04-06"))

    def test_editorial_update(self):
        self.event("premier", "2026-04-04", "2026-04-03")
        result = self.build("2026-04-03")
        for path in ("/", "/agenda/", "/evenements/premier/"):
            self.assertEqual(result[path], "2026-04-03T00:00:00+02:00")
        self.assertEqual(result["/evenements/"], "2026-04-01T00:00:00+02:00")


if __name__ == "__main__":
    unittest.main()
