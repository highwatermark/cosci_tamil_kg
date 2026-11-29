"""Regression tests for preserving complete items in size-limited blind song packets."""
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import random
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_sangam_packets as packets


class SizingCorpus:
    def exists(self, ref):
        return True

    def unit_text(self, ref):
        number = int(ref.rsplit(":", 1)[1])
        line = "அ" * (100 + (number % 7) * 50)
        return "fixture", [(1, line)], None, []

    def block(self, ref):
        _, lines, _, _ = self.unit_text(ref)
        return [f"### {ref}: fixture", "   1 " + lines[0][1], "Marked reading: synthetic fixture"]


def render_fixture(pilot=False, **options):
    links = [
        dict(a=i, b=f"arutpa:{320 + i}", type="agrees",
             note="Sizing placeholder.", teaches="Sizing placeholder.")
        for i in range(1, 46)
    ]
    verses = {str(i): {"voice": "other"} for i in range(1, 55)}
    controls = {}
    for offset, grade in enumerate(("sound", "weak", "forced")):
        controls[grade] = [
            dict(s=f"arutpa:{500 + offset * 30 + i}", o=f"arutpa:{800 + i}", p="AGREES",
                 audit=grade, _note="Control placeholder.", _teaches="Sizing placeholder.")
            for i in range(12)
        ]
    chapter = packets.THEMES / "arutpa/ch205.json"
    return packets.assemble(
        Path("sizing-only"), [("arutpa", 205)], random.Random(31), SizingCorpus(),
        {"pool": controls}, "song", pilot, {chapter: {"links": links, "verses": verses}}, **options
    )


class PacketBudgetTest(unittest.TestCase):
    def test_wave32_controls_use_agreed_external_ballots(self):
        grading = packets.THEMES / "sangam_grading"
        pool = packets.agreed_controls.pools(grading, 32, random.Random(32), packets.public_link_field)
        for grade, expected in (("sound", (29, 24)), ("weak", (19, 7))):
            origins = [e["_control_fields"]["calibration_source"] for e in pool[grade]]
            self.assertEqual(origins.count("wave31-regrade"), expected[1])
            self.assertEqual(sum(source.startswith("wave29/") for source in origins), expected[0])
            self.assertTrue(origins[-1].startswith("wave29/"))
            self.assertNotIn(("arutpa:4367", "tiruvasagam:270"), [(e["s"], e["o"]) for e in pool[grade]])

    def test_legacy_default_fingerprint(self):
        files, key, _ = render_fixture()
        digest = hashlib.sha256()
        for name, body in files.items():
            digest.update(name.encode() + b"\0" + body.encode() + b"\0")
        digest.update(json.dumps(key, ensure_ascii=False, indent=1).encode())
        self.assertEqual(digest.hexdigest(),
                         "c931ad84a3a4eb3e61990a7ace730e722a895d5f508264fefc9b5ced3d2931bb")

    def checked_items(self, files, key):
        by_packet = defaultdict(list)
        for row in key:
            by_packet[row["packet"]].append(row)
        complete = Counter()
        for number, rows in by_packet.items():
            sections = re.split(r"(?m)^## ", files[f"packet_{number}.md"])[1:]
            self.assertEqual(len(sections), len(rows))
            links = [r for r in rows if r["part"] == "A"]
            retags = [r for r in rows if r["part"] == "B"]
            self.assertLessEqual(sum(r["kind"] == "proposal" for r in links), packets.PER_PACKET)
            self.assertLessEqual(len(retags), packets.PER_PACKET_B["song"])
            endpoints = {ref for row in links for ref in (row["a"], row["b"])}
            self.assertTrue(endpoints.isdisjoint(row["id"] for row in retags))
            for row, section in zip(rows, sections):
                body = section.split("\n# Part ", 1)[0].rstrip()
                fields = {k: v for k, v in row.items() if k not in ("packet", "order")}
                complete[json.dumps(fields, sort_keys=True), body] += 1
        return complete

    def test_bounded_layout_keeps_entire_items_and_sealed_controls(self):
        for pilot, expected_controls in [(False, 6), (True, 3)]:
            with self.subTest(pilot=pilot):
                full, original_key, _ = render_fixture(pilot)
                split, new_key, _ = render_fixture(pilot, max_song_packet_chars=4500)
                self.assertGreater(len(split), len(full))
                self.assertLessEqual(max(map(len, split.values())), 4500)
                self.assertEqual(self.checked_items(full, original_key), self.checked_items(split, new_key))
                counts = Counter(row["kind"] for row in new_key)
                self.assertEqual(counts, {"proposal": 45, "retag": 54, "calibration": expected_controls})

    def test_indivisible_item_reports_its_id_and_required_size(self):
        expected = r"Complete song item arutpa:.+ requires [0-9]+ packet characters; --max-song-packet-chars is 100\."
        with self.assertRaisesRegex(SystemExit, expected):
            render_fixture(max_song_packet_chars=100)


if __name__ == "__main__":
    unittest.main()
