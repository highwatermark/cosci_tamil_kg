"""Run with python3 -I scripts/test_check_packet_sources.py. All reference probes are synthetic."""
from collections import defaultdict
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_packet_sources as audit


class PacketSourceTest(unittest.TestCase):
    def setUp(self):
        audit.issues.clear()
        audit.counts.clear()
        self.witness = audit.WitnessIndex.__new__(audit.WitnessIndex)
        self.witness.sources = defaultdict(set)
        self.witness.aligned = defaultdict(list)
        self.witness.public = ""
        self.ids = ("kural:1", "naladiyar:42")

    def reasons(self):
        return {reason for reason, _ in audit.issues}

    def test_anonymous_attribution_on_second_endpoint(self):
        self.witness.check("The commentators supply a different conclusion.", self.ids, "note")
        self.assertIn("unnamed-Naladiyar-attribution", self.reasons())

    def test_neutral_editorial_status(self):
        self.witness.check("Mudaliar’s commentary is unavailable.", self.ids, "flag", True)
        self.assertFalse(audit.issues)

    def test_verified_public_domain_editor(self):
        with (audit.ROOT / "kg/siddhar/nodes.jsonl").open() as rows:
            note = next(row["nuance"] for line in rows if (row := json.loads(line))["id"] == "siddhar:866")
        self.witness.check(note, ("siddhar:866",), "nuance")
        self.assertFalse(audit.issues)
        self.witness.check(note + " An additional editorial claim follows.", ("siddhar:866",), "nuance")
        self.assertIn("unnamed-Siddhar-editorial-attribution", self.reasons())

    def test_appended_attribution_after_neutral_status(self):
        self.witness.check("Mudaliar’s commentary is unavailable. The commentators explain the verb.",
                           self.ids, "flag", True)
        self.assertIn("named-witness", self.reasons())

    def test_restricted_structured_key(self):
        audit.scan_tree({"outer": [{"hart": "placeholder"}]}, self.ids, "record", self.witness)
        self.assertIn("restricted structured field", self.reasons())

    def test_short_exclusive_quote_and_primary_exception(self):
        words = "மாதிரிச் சோதனைச் சொற்றொடர்"
        self.witness.aligned["naladiyar:42"].append(("synthetic", audit.normalized(words)))
        value = f"The note quotes “{words}”."
        self.witness.check(value, self.ids, "note")
        self.assertIn("aligned short quoted/standalone overlap synthetic", self.reasons())
        audit.issues.clear()
        self.witness.public = audit.normalized(words)
        self.witness.check(value, self.ids, "note")
        self.assertFalse(audit.issues)

    def test_modern_near_match(self):
        source = "twelve paper lanterns hover above seven blue wooden shipping crates"
        self.witness.aligned["naladiyar:42"].append(("synthetic", audit.normalized(source)))
        self.witness.check(source.replace("above", "over"), self.ids, "note")
        self.assertIn("aligned near-match synthetic", self.reasons())

    def test_altered_endpoint_and_ineligible_blind_context(self):
        corpus = audit.packets.Corpus()
        vid = "naladiyar:42"
        block = corpus.block(vid)
        index = next(i for i, line in enumerate(block) if line.startswith("Tamil:"))
        block[index] += " QA"
        audit.exact_primary(corpus, vid, block)
        self.assertIn("missing/altered primary", self.reasons())
        row = {"id": "tiruvasagam:219", "book": "tiruvasagam", "fieldset": "song", "order": 1}
        blind = audit.packets.part_b_lines(corpus, row, 1)[:-1]
        blind.insert(1, "Marked reading: QA")
        audit.check_blind(row, blind, corpus, "song", set())
        self.assertIn("ineligible Part B line", self.reasons())


if __name__ == "__main__":
    unittest.main()
