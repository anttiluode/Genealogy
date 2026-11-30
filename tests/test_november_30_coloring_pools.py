"""Regression guard for the November 30 coloring fork."""
import unittest
from pathlib import Path
from scripts.validate_data import load_atlas, validate_atlas

ROOT = Path(__file__).resolve().parents[1]

class ColoringPoolsTests(unittest.TestCase):
    def test_atlas(self):
        atlas = load_atlas(ROOT)
        self.assertEqual([], validate_atlas(atlas))
        for name in ("ColoringClaude", "ColoringSol"):
            self.assertEqual(1, sum(n["id"] == name for n in atlas["nodes"]))
            self.assertEqual(1, sum(r["name"] == name for r in atlas["repos"]))
            self.assertGreaterEqual(sum(e["node"] == name for e in atlas["evidence"]), 2)
        self.assertGreaterEqual(len(atlas["repos"]), 712)
        self.assertTrue(any(e["source"] == "ColoringClaude" and e["target"] == "ColoringSol" and e["type"] == "extracts" for e in atlas["edges"]))
        self.assertTrue(any(e["source"] == "ColoringSol" and e["target"] == "ColoringClaude" and e["type"] == "corrects" for e in atlas["edges"]))
        self.assertTrue(any(q["id"] == "nov30-coloring-reader-lens" and q["state"] == "open" for q in atlas["questions"]))

    def test_wall(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('id="nov30-coloring-pools"', html)
        for name in ("ColoringClaude", "ColoringSol"):
            self.assertIn(f'data-mad-node="{name}"', html)

if __name__ == "__main__":
    unittest.main()
