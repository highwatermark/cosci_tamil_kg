"""Run with python3 -I scripts/test_check_packet_sources.py. All reference probes are synthetic."""
from collections import Counter, defaultdict
from contextlib import redirect_stdout
import hashlib
from io import StringIO
import json
from pathlib import Path
import sys
import unittest
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_packet_sources as audit

# Tests that read Project Madurai source files run only where the local mirror exists;
# a fresh clone skips them (README, "Set it up yourself").
NEEDS_MIRROR = unittest.skipUnless((Path(__file__).resolve().parent.parent / "data" / "text").is_dir(),
                                   "needs the local Project Madurai mirror in data/text/")


class PacketSourceTest(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.object(audit, "issues", set()))
        self.enterContext(patch.object(audit, "counts", Counter()))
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

    def test_tamil_divine_name_which_also_names_a_commentator(self):
        name = "கருணாநிதி"
        source = ("arutpa:4706",)
        audit.scan_tree({"deity": name}, source, source[0], self.witness, verse_fields=True)
        self.assertFalse(audit.issues)
        self.assertEqual(audit.counts["divine names verified in the cited primary Tamil"], 1)
        for row, ids in [({"deity": name}, ("kural:1",)),
                         ({"reading": name}, source),
                         ({"claims": [{"deity": name}]}, source),
                         ({"deity": name + " உரை"}, source)]:
            with self.subTest(row=row, ids=ids):
                audit.issues.clear()
                audit.scan_tree(row, ids, ids[0], self.witness, verse_fields=True)
                self.assertIn("named-witness", self.reasons())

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

    def test_four_tamil_tokens_confirmed_from_the_cited_primary(self):
        vid = "kural:270"
        first, second = map(audit.packets.bm.tamil_only, audit.packets.bm.graph_tamil(vid))
        # A fresh division into four tokens straddles the two printed lines.
        tamil = " ".join((first[-8:-4], first[-4:], second[:4], second[4:8]))
        self.witness.add(tamil, "synthetic")
        self.assertEqual(self.witness.hits(tamil), ["synthetic"])
        self.assertEqual(self.witness.unconfirmed_hits(tamil, ("kural:1", vid)), [])
        self.assertEqual(self.witness.unconfirmed_hits(tamil, ("kural:1",)), ["synthetic"])
        self.assertEqual(self.witness.unconfirmed_hits(tamil, ()), ["synthetic"])

        english = "paper lanterns hover above seven blue shipping crates"
        self.witness.add(english, "synthetic")
        self.witness.check(tamil + " " + english, (vid,), "note")
        self.assertIn("exclusive overlap synthetic", self.reasons())

    def test_eight_word_english_exception_requires_exact_source_field_and_id(self):
        english = "paper lanterns hover above seven blue shipping crates"
        self.assertEqual(len(audit.tokenize(english)), 8)
        self.witness.add(english, "synthetic")
        self.witness.add(english, "second-source")
        vid = "kural:1"
        digest = hashlib.sha256(english.encode()).hexdigest()
        with patch.dict(audit.REVIEWED, {(vid, digest, "synthetic"): "test fixture"}):
            self.assertEqual(self.witness.unconfirmed_hits(english, (vid,)), ["second-source"])
            self.assertEqual(self.witness.unconfirmed_hits(english + ".", (vid,)), ["second-source", "synthetic"])
            self.assertEqual(self.witness.unconfirmed_hits(english, ("kural:2",)), ["second-source", "synthetic"])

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
        audit.check_blind(row, blind, corpus, "song", set(), self.witness)
        self.assertIn("ineligible Part B line", self.reasons())


    @NEEDS_MIRROR
    def test_printed_bharathi_heading_is_exempt_only_in_its_bibliographic_field(self):
        corpus = audit.packets.Corpus()
        for vid in ("bharathi:kuyil:9:1-30", "bharathi:panchali:2:763-782"):
            with self.subTest(vid=vid):
                audit.issues.clear()
                row = {"id": vid, "book": "bharathi", "fieldset": "narrative", "order": 1}
                blind = audit.packets.part_b_lines(corpus, row, 1)[:-1]
                title = corpus.new_resolve(vid)[0]["poem_title"]
                self.witness.add(title, "synthetic")
                audit.check_blind(row, blind, corpus, "narrative", set(), self.witness)
                self.assertFalse(audit.issues)
                self.witness.check(title, (vid,), "note")
                self.assertIn("exclusive overlap synthetic", self.reasons())
                audit.issues.clear()
                blind[1] += " extra"
                audit.check_blind(row, blind, corpus, "narrative", set(), self.witness)
                self.assertIn("exclusive overlap synthetic", self.reasons())

    def test_mixed_brief_generation_checks_before_writing(self):
        packets = audit.packets
        corpus = packets.Corpus()
        probe = "twelve paper lanterns hover above seven blue wooden shipping crates"
        self.witness.add(probe, "synthetic")
        with TemporaryDirectory() as directory:
            root = Path(directory)
            themes, dest = root / "chapters", root / "destination"
            chapters = {"thirikadugam": {"verses": {"1": {"domain": "virtue"}}, "links": []},
                        "tiruvasagam": {"verses": {"2": {"voice": "poet"}},
                                       "links": [{"a": "1", "b": "kural:1", "type": "echo",
                                                  "note": "Independent note.", "teaches": "Independent contrast."}]}}
            paths = []
            for book, obj in chapters.items():
                path = themes / book / "ch001.json"
                path.parent.mkdir(parents=True)
                path.write_text(json.dumps(obj))
                paths.append(path)
            (dest / "ethics").mkdir(parents=True)
            sentinel = dest / "ethics" / "packet_1.md"
            sentinel.write_bytes(b"existing packet")
            (dest / "ethics" / "key.json").write_bytes(b"existing key")

            def snapshot():
                return {p.relative_to(dest): p.read_bytes() for p in dest.rglob("*") if p.is_file()}

            before = snapshot()
            original_block = corpus.block

            def contaminated(vid):
                lines = original_block(vid)
                return lines + ["Marker's nuance: " + probe] if vid == "kural:1" else lines

            args = ["make_sangam_packets", str(dest), *(book + ":1" for book in chapters)]
            with (patch.object(packets, "THEMES", themes), patch.object(packets, "Corpus", return_value=corpus),
                  patch.object(packets, "calibration_pool", return_value={}), patch.object(packets, "CAL_PER_40", 0),
                  patch.object(audit, "WitnessIndex", return_value=self.witness), patch.object(sys, "argv", args)):
                output = StringIO()
                with (patch.object(corpus, "block", side_effect=contaminated), redirect_stdout(output),
                      patch.object(Path, "write_text", side_effect=AssertionError("write before source approval")),
                      patch.object(Path, "write_bytes", side_effect=AssertionError("write before source approval"))):
                    self.assertEqual(packets.main(), 1)
                self.assertIn("exclusive overlap synthetic", output.getvalue())
                self.assertNotIn(probe, output.getvalue())
                self.assertEqual(snapshot(), before)

                original_blind = packets.part_b_lines

                def contaminated_blind(corpus, row, order):
                    lines = original_blind(corpus, row, order)
                    if row["fieldset"] == "song":
                        lines.insert(1, "HEADING: " + probe)
                    return lines

                with (patch.object(packets, "part_b_lines", side_effect=contaminated_blind),
                      redirect_stdout(StringIO()) as blind_output):
                    self.assertEqual(packets.main(), 1)
                    self.assertIn("exclusive overlap synthetic", blind_output.getvalue())
                    self.assertNotIn(probe, blind_output.getvalue())
                    self.assertEqual(snapshot(), before)

                with redirect_stdout(StringIO()):
                    self.assertEqual(packets.main(), 0)
                    clean = snapshot()
                    self.assertEqual(len(clean), 4)
                    self.assertEqual(packets.main(), 0)
                    self.assertEqual(snapshot(), clean)
                    with patch.object(sys, "argv", ["check_packet_sources", str(dest), *map(str, paths)]):
                        self.assertFalse(audit.main())


if __name__ == "__main__":
    unittest.main()
