"""Run with python3 -I scripts/test_parse_siddhar.py against the local source mirrors."""
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import parse_siddhar as parser

# Tests that read Project Madurai source files run only where the local mirror exists;
# a fresh clone skips them (README, "Set it up yourself").
NEEDS_MIRROR = unittest.skipUnless((Path(__file__).resolve().parent.parent / "data" / "text").is_dir(),
                                   "needs the local Project Madurai mirror in data/text/")


class PattinatharTest(unittest.TestCase):
    @NEEDS_MIRROR
    def test_marked_verse_line_and_its_numbered_variant(self):
        work = "thirukkazhumala-mummanikkovai"
        seg = next(s for s in parser.SEGMENTS if s[4] == work)
        lines = parser.file_lines(seg[0])
        unit = next(u for u in parser.parse_segment(lines, seg, []) if u.number == 10)
        primary = [line.strip() for line in lines[932:966]]
        self.assertTrue(primary[12].startswith("[1] "))
        primary[12] = primary[12].removeprefix("[1] ")
        self.assertEqual(unit.tamil, primary)
        self.assertTrue(lines[967].startswith("[1] ") and lines[967].endswith(".10"))
        self.assertEqual(unit.notes, [lines[967].removesuffix(".10")])
        with parser.OUT.open(encoding="utf-8") as source:
            record = next(r for line in source if (r := json.loads(line))["seq"] == 851)
        self.assertEqual(record["id"], f"siddhar:{work}:10")
        self.assertEqual(record["tamil"], primary)
        self.assertEqual(record["variant_notes"], unit.notes)


@NEEDS_MIRROR
class SivavakkiyamTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        seg = next(s for s in parser.SEGMENTS if s[4] == "sivavakkiyam")
        cls.lines = parser.file_lines(seg[0])
        cls.units = parser.parse_segment(cls.lines, seg, [])
        with parser.OUT.open(encoding="utf-8") as source:
            cls.records = [row for line in source if (row := json.loads(line))["work"] == seg[4]]

    def test_quatrains_and_checked_in_records(self):
        self.assertEqual([u.number for u in self.units], list(range(525)))
        self.assertEqual(len(self.records), len(self.units))
        filtered = all(not record["glosses"] for record in self.records)
        for unit, record in zip(self.units, self.records):
            with self.subTest(verse=unit.number):
                self.assertEqual(len(unit.tamil), 4)
                self.assertEqual(record["number"], unit.number)
                self.assertEqual(record["sources"][0]["line"], unit.line)
                # On failure, report only the verse and field, never the local apparatus.
                self.assertTrue(record["tamil"] == unit.tamil, "verse text differs")
                expected_glosses = unit.glosses or None
                if filtered and unit.glosses:
                    expected_glosses = []
                self.assertTrue(record["glosses"] == expected_glosses, "glosses differ")

    def test_editorial_lines_follow_their_headwords(self):
        self.assertTrue(self.units[505].tamil == self.lines[2643:2647], "verse 505 lines")
        self.assertFalse(self.units[418].glosses)
        for number, line in [(419, 2184), (481, 2551), (503, 2637), (505, 2648), (506, 2650)]:
            with self.subTest(verse=number, line=line):
                note = self.lines[line - 1].strip()
                if number == 505:
                    self.assertTrue(note.endswith("505"))
                    note = note[:-3].rstrip()
                if number == 481:
                    self.assertTrue(note.startswith("481."))
                    note = note[4:].lstrip()
                owners = [u.number for u in self.units for gloss in u.glosses if gloss == note]
                self.assertEqual(owners, [number])
                self.assertFalse(any(note in s for u in self.units for s in u.tamil))


if __name__ == "__main__":
    unittest.main()
