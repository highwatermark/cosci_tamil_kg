"""Check the separation of Prabandham verse text from printed stanza numbers."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from parse_prabandham import split_tail


class PrabandhamNumberTest(unittest.TestCase):
    def test_number_after_the_period_in_pasuram_586(self):
        verse = "அவரடியா ராகுவரே."
        for lines in ([verse + " 10:"], [verse + " 10:", "அறுசீர் விருத்தம்"]):
            with self.subTest(lines=lines):
                self.assertEqual(split_tail(lines), ([verse], "10:"))
        self.assertEqual(split_tail([verse]), ([verse], None))


if __name__ == "__main__":
    unittest.main()
