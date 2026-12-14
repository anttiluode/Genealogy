from pathlib import Path
import unittest
from scripts.validate_data import load_atlas

ROOT = Path(__file__).resolve().parents[1]
NEW = {"ConceptEyeTaxonomy2", "ClockfieldVortex", "ClockfieldAstra63", "AnttisBrain3", "AnttisBrainIV"}

class ListeningLoopsTests(unittest.TestCase):
    def test_nodes_are_unique_reviewed_and_visible(self):
        atlas = load_atlas(ROOT)
        html = (ROOT / "index.html").read_text()
        chapter = html.split('id="dec13-14-listening-loops"', 1)[1].split('</section>', 1)[0]
        self.assertIn('href="#dec13-14-listening-loops"', html)
        self.assertIn('7 REPORTED DECEMBER 14 COMMITS', chapter)
        for node in NEW:
            self.assertEqual(sum(r["id"] == node for r in atlas["nodes"]), 1)
            self.assertTrue(any(r["name"] == node and r["inventory_status"] == "reviewed" for r in atlas["repos"]))
            self.assertIn(f'data-mad-node="{node}"', chapter)
            self.assertTrue(any(e["node"] == node for e in atlas["evidence"]))

    def test_corrections_and_negative_transfer_are_preserved(self):
        atlas = load_atlas(ROOT)
        nodes = {n["id"]: n for n in atlas["nodes"]}
        evidence = {e["id"]: e for e in atlas["evidence"]}
        self.assertEqual(nodes["ConceptEyeTaxonomy"]["confidence"], "high")
        self.assertEqual(evidence["dec13-subtotal-transfer-null"]["result"], "contradicts")
        self.assertEqual(evidence["dec14-transformer-rotation-null"]["result"], "contradicts")
