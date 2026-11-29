"""Regression checks for a grader's printed ballot and optional final count summary."""
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from collect_blind_grade import canonical_answer
from run_blind_grader import decode_answer


class PrintedBallotTest(unittest.TestCase):
    def test_count_summary_preserves_the_original_ballot(self):
        ballot = {"links": [], "songs": [{"id": "test:1", "note": "தமிழ்"}]}
        body = json.dumps(ballot, ensure_ascii=False)
        fenced = "```json\n" + body + "\n```"
        response = fenced + "\n\n- **Part A:** 0 links.\n- **Part B voice:** poet 1."
        for text in (body, fenced, response):
            self.assertEqual(decode_answer(text), ballot)
            self.assertEqual(canonical_answer(text), canonical_answer(body))

    def test_ambiguous_incomplete_or_malformed_returns_stay_invalid(self):
        fenced = '```json\n{"links": [], "songs": []}\n```'
        for text in (fenced + "\n" + fenced, fenced + "\nRevised ballot follows.",
                     fenced + '\n- **Part A:** 0. {"links": []}', fenced[:-3],
                     '```json\n{"links": [}\n```', '{"links":"invalid"}'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                decode_answer(text)


if __name__ == "__main__":
    unittest.main()
