from pathlib import Path
import unittest
from scripts.validate_data import load_atlas

ROOT = Path(__file__).resolve().parents[1]
NEW = {"MotorCircuitLLM2", "MotorCircuitLLM2Claude", "QwenDungeon", "QwenWarehouse", "OneMoreFish", "InnerSpace", "Builder"}

class ReadRotateActTests(unittest.TestCase):
    def test_nodes_are_reviewed_linked_and_visible(self):
        atlas = load_atlas(ROOT)
        html = (ROOT / "index.html").read_text()
        chapter = html.split('id="dec14-read-rotate-act"', 1)[1].split('</section>', 1)[0]
        self.assertIn('href="#dec14-read-rotate-act"', html)
        for node in NEW:
            self.assertEqual(sum(r["id"] == node for r in atlas["nodes"]), 1)
            self.assertTrue(any(r["name"] == node and r["inventory_status"] == "reviewed" for r in atlas["repos"]))
            self.assertTrue(any(e["target"] == node for e in atlas["edges"]))
            self.assertIn(f'data-mad-node="{node}"', chapter)
        self.assertEqual(sum(r["id"] == "AnttisBrainIV" for r in atlas["nodes"]), 1)

    def test_motor_controls_preserved(self):
        atlas = load_atlas(ROOT)
        evidence = {e["id"]: e for e in atlas["evidence"]}
        for key in ("dec14-motorcircuitllm2", "dec14-motorcircuitllm2claude"):
            self.assertEqual(evidence[key]["result"], "mixed")
        metrics = {m["name"]: m["value"] for m in evidence["dec14-motorcircuitllm2claude"]["metrics"]}
        self.assertEqual(metrics["felt location /384"], 376)
        self.assertEqual(metrics["shuffled walks /32"], 1)
