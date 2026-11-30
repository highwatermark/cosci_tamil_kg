"""Regression checks for modern witnesses in legacy free-text grading endpoints.

Run from the repository root with python3 -I scripts/test_witness_rights.py.
"""
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import export_viz
import make_sangam_packets as packets
import witness_rights as rights

# Tests that read Project Madurai source files run only where the local mirror exists;
# a fresh clone skips them (README, "Set it up yourself").
NEEDS_MIRROR = unittest.skipUnless((Path(__file__).resolve().parent.parent / "data" / "text").is_dir(),
                                   "needs the local Project Madurai mirror in data/text/")


class WitnessRightsTest(unittest.TestCase):
    @NEEDS_MIRROR
    def test_narrative_heading_requires_its_printed_title_range_and_field(self):
        section = packets.bm.load_new("bharathi")[1][58]
        title = section["record"]["poem_title"]
        chapter = {"book": "bharathi", "num": 58, "title": section["title"], "theme": "Independent reading."}
        witness = Mock()
        witness.unconfirmed_hits.side_effect = lambda value, ids: ["synthetic"] if title in value else []
        part = {"modern": {"verses": {}, "chapters": {"bh:58": chapter}}}
        with patch.object(export_viz.source_audit, "start_run", return_value=witness):
            export_viz.check_public_sources({}, part)
            chapter["title"] = title + " · 1–263"
            with self.assertRaisesRegex(ValueError, "unapproved witness text"):
                export_viz.check_public_sources({}, part)
            chapter.update(title=section["title"], theme=title)
            with self.assertRaisesRegex(ValueError, "unapproved witness text"):
                export_viz.check_public_sources({}, part)

    def test_bharathi_credit_is_limited_to_the_verified_byline(self):
        role, name = packets.bm.BHARATHI_SOURCES["bharathi:desiya:18"]
        witness = Mock()
        witness.unconfirmed_hits.side_effect = lambda value, ids: ["synthetic"] if value == name else []
        verse = {"book": "bharathi", "ch": "bh:14", "source_poet": name, "poet_role": role}
        part = {"modern": {"verses": {"bh:desiya:18": verse}}}
        with patch.object(export_viz.source_audit, "start_run", return_value=witness):
            export_viz.check_public_sources({}, part)
            verse["source_poet"] = "unverified attribution"
            with self.assertRaisesRegex(ValueError, "unverified source poet"):
                export_viz.check_public_sources({}, part)
            verse.update(source_poet=name, reading=name)
            with self.assertRaisesRegex(ValueError, "unapproved witness text"):
                export_viz.check_public_sources({}, part)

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

    def test_reviewed_anonymous_editorial_fields(self):
        corpus = packets.Corpus()
        for verse in ("siddhar:244", "siddhar:297", "siddhar:1170", "siddhar:1710", "siddhar:1741", "siddhar:1815"):
            value = corpus.nodes[verse]["nuance"]
            self.assertTrue(rights.reviewed_private_passage(value), verse)
            self.assertFalse(any(line.startswith("Marker's nuance:") for line in corpus.block(verse)), verse)
        self.assertTrue(any(line.startswith("Marker's nuance:") for line in corpus.block("siddhar:866")))

    def test_reviewed_readings_and_nuances_in_packets(self):
        corpus = packets.Corpus()
        for vid in ("siddhar:31", "siddhar:295", "thiruppugazh:259", "thiruppugazh:1028",
                    "civaka_cintamani:3041"):
            with self.subTest(verse=vid):
                legacy = (corpus.nodes.get(vid) or corpus.marks[vid])["reading"]
                self.assertTrue(rights.reviewed_private_passage(legacy))
                self.assertFalse(rights.public_passage(legacy))
                replacement = rights.public_reading(vid, legacy)
                self.assertTrue(bool(replacement) and replacement != legacy)
                lines = corpus.block(vid)
                self.assertTrue("Marked reading: " + replacement in lines)
                self.assertFalse(any(legacy in line for line in lines))
        for vid in ("tirumanthiram:1538", "tirumanthiram:1670"):
            with self.subTest(verse=vid):
                legacy = corpus.nodes[vid]["nuance"]
                self.assertTrue(rights.reviewed_private_passage(legacy))
                self.assertFalse(rights.public_nuance(vid, legacy))
                self.assertFalse(any(line.startswith("Marker's nuance:") for line in corpus.block(vid)))

    def test_reviewed_link_fields_in_packets_and_atlas(self):
        cases = (
            ("tirumanthiram", "tirumanthiram:43", "thiruppugazh:1028", "note"),
            ("tirumanthiram", "tirumanthiram:274", "thiruppugazh:1028", "note"),
            ("groups/epics_great", "civaka_cintamani:2812", "civaka_cintamani:511", "teaches"),
            ("groups/epics_minor", "neelakesi:74", "siddhar:295", "note"),
            ("groups/ettuthogai_akam", "akananuru:366", "purananuru:24", "note"),
        )
        for folder, a, b, field in cases:
            with self.subTest(source=a, target=b, field=field):
                raw = packets.read_jsonl(rights.ROOT / "kg" / folder / "edges.jsonl")
                edge, = (e for e in raw if e["s"] == a and e["o"] == b and field in e)
                value = edge[field]
                self.assertTrue(rights.reviewed_private_passage(value))
                self.assertFalse(packets.public_link_field(value, a, b))
                label = "Teaching note" if field == "teaches" else "Link note"
                self.assertTrue(export_viz.link_text(value, edge, label) == f"{label} withheld from public display.")

    def test_editorial_lines_in_old_verses(self):
        corpus = packets.Corpus()
        for verse, length in (("siddhar:851", 34), ("siddhar:1469", 4)):
            with self.subTest(verse=verse):
                legacy = corpus.nodes[verse]["tamil"]
                repaired = rights.public_tamil(verse, legacy)
                self.assertTrue(repaired == legacy[:length])
                self.assertTrue(rights.public_tamil(verse, repaired) == repaired)
                self.assertTrue("Tamil: " + " / ".join(repaired) in corpus.block(verse))
                with self.assertRaises(ValueError):
                    rights.public_tamil(verse, repaired + ["unverified text"])


if __name__ == "__main__":
    unittest.main()
