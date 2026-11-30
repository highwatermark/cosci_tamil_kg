"""Check verse boundaries and printed stanza numbers against the Prabandham witnesses."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from parse_prabandham import raw_units, recover_thandakam_line, split_tail

# Tests that read Project Madurai source files run only where the local mirror exists;
# a fresh clone skips them (README, "Set it up yourself").
NEEDS_MIRROR = unittest.skipUnless((Path(__file__).resolve().parent.parent / "data" / "text").is_dir(),
                                   "needs the local Project Madurai mirror in data/text/")


class PrabandhamNumberTest(unittest.TestCase):
    @NEEDS_MIRROR
    def test_verse_line_lost_at_malformed_html_break_in_2035(self):
        stanza = next(u for u in raw_units() if u["file"] == "pmuni0007" and u["label"] == 2035)
        lines, ref = split_tail(stanza["lines"])
        self.assertEqual((len(lines), ref), (8, "4"))
        self.assertEqual(lines[-3:], ["மனத்தினால் சிரத்தை தன்னால்,", "வேட்கைமீ தூர வாங்கி", "விழுங்கினேற் கினிய வாறே."])
        self.assertEqual(recover_thandakam_line(stanza["lines"]), stanza["lines"])

    def test_number_after_the_period_in_pasuram_586(self):
        verse = "அவரடியா ராகுவரே."
        for lines in ([verse + " 10:"], [verse + " 10:", "அறுசீர் விருத்தம்"]):
            with self.subTest(lines=lines):
                self.assertEqual(split_tail(lines), ([verse], "10:"))
        self.assertEqual(split_tail([verse]), ([verse], None))


if __name__ == "__main__":
    unittest.main()
