"""Regression guard for the November 29 Signal2Noise chapter."""
import unittest
from pathlib import Path
from scripts.validate_data import load_atlas, validate_atlas

ROOT = Path(__file__).resolve().parents[1]

class Signal2NoiseTests(unittest.TestCase):
    def test_atlas(self):
        atlas = load_atlas(ROOT)
        self.assertEqual([], validate_atlas(atlas))
        self.assertEqual(1, sum(n["id"] == "Signal2Noise" for n in atlas["nodes"]))
        self.assertEqual(1, sum(r["name"] == "Signal2Noise" for r in atlas["repos"]))
        self.assertGreaterEqual(len(atlas["repos"]), 710)
        self.assertTrue(any(e["source"] == "ProofSearchExperiments" and e["target"] == "Signal2Noise" and e["type"] == "converges" for e in atlas["edges"]))
        self.assertGreaterEqual(sum(e["node"] == "Signal2Noise" for e in atlas["evidence"]), 3)
    def test_wall(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('id="nov29-signal-to-noise"', html)
        self.assertIn('data-mad-node="Signal2Noise"', html)

if __name__ == "__main__":
    unittest.main()
