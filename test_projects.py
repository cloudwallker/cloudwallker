import json
import unittest

from projects import ROOT, directory, search


class ProjectIndexTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))

    def test_directories_are_complete_and_unique(self):
        names = [row["name"].casefold() for row in self.data]
        self.assertEqual(len(set(names)), len(names))
        for zh, file in [(True, "PROJECTS_ZH.md"), (False, "PROJECTS.md")]:
            self.assertEqual(directory(self.data, zh), (ROOT / file).read_text(encoding="utf-8"))
            self.assertTrue(all(row["zh"] and row["en"] for row in self.data))

    def test_mixed_languages_and_exact_language_filter(self):
        matches = list(search(self.data, ["ＰｏｓｔｇｒｅＳＱＬ", "只读"], "python"))
        self.assertIn("pgscope-mcp", [row["name"] for row in matches])
        self.assertEqual(list(search(self.data, ["pgscope"], "py")), [])
        self.assertEqual(list(search(self.data, ["unmatched-project-000"])), [])
        with self.assertRaises(ValueError):
            list(search(self.data, ["  "]))
