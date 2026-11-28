"""Regression checks for modern witnesses in legacy free-text grading endpoints.

Run from the repository root with python3 -I scripts/test_witness_rights.py.
"""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_sangam_packets as packets
import witness_rights as rights


class WitnessRightsTest(unittest.TestCase):
    def test_interpretations_and_historical_names(self):
        for name in ("Shanmuganar", "Mudaliar", "Kalaignar", "Sengalvaraya"):
            self.assertFalse(rights.public_passage(f"{name} gives this clause a second interpretation.", "naladiyar"))
        self.assertFalse(rights.public_passage("The commentators offer an explanation of the final verb.", "naladiyar"))
        self.assertTrue(rights.public_passage("Shanmukha rides the peacock."))
        self.assertTrue(rights.public_passage("Parimelazhagar and Manakkudavar disagree on the pronoun.", "kural"))

    def test_blind_legacy_endpoints(self):
        corpus = packets.Corpus()
        for verse in ("naladiyar:42", "naladiyar:77", "naladiyar:93", "kural:1271", "thiruppugazh:753"):
            block = corpus.block(verse)
            self.assertFalse(any(line.startswith("Marker's nuance:") for line in block), verse)
            self.assertIn("Tamil: " + " / ".join(corpus.nodes[verse]["tamil"]), block)
            self.assertTrue(any(line.startswith("Marked reading: ") for line in block))
        for verse in ("kural:1268", "naladiyar:319"):
            self.assertIn("Marked reading: " + rights.public_annotations()[verse]["reading"], corpus.block(verse))

    def test_link_field_checks_both_endpoints(self):
        field = {"first": "The commentators give the verb a second interpretation."}
        self.assertFalse(packets.public_link_field(field, "tiruvasagam:1", "naladiyar:319"))
        self.assertFalse(packets.public_link_field(field, "naladiyar:319", "tiruvasagam:1"))
        self.assertTrue(packets.public_link_field("Both speakers address the hills.", "naladiyar:319", "tiruvasagam:1"))


if __name__ == "__main__":
    unittest.main()
