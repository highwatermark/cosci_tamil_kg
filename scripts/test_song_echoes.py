"""Run with python3 -I scripts/test_song_echoes.py."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import book_marks


class SongEchoTest(unittest.TestCase):
    def test_printed_line_with_palatal_sandhi(self):
        words = book_marks.graph_tamil("arutpa:4371")[0]
        target = book_marks.graph_tamil("tiruvasagam:155")
        size = len(book_marks.tamil_only(words))
        self.assertEqual(book_marks.echo_target_span(words, target), (0, size))
        self.assertNotEqual(book_marks.tamil_only(words), book_marks.tamil_only(target[0]))
        self.assertIsNone(book_marks.echo_target_span(words, book_marks.graph_tamil("tirumanthiram:2453")))

    def test_printed_boundary_and_following_consonant_are_required(self):
        words = "அரும்பெரும்"
        for invalid in (["அரும்பெருஞ்சோதி"], ["அரும்பெருஞ்", "தாளம்"], ["அரும்பெருஞ்"]):
            with self.subTest(lines=invalid):
                self.assertIsNone(book_marks.echo_target_span(words, invalid))
        self.assertEqual(book_marks.echo_target_span(words, ["அரும்", "பெரும்"]), (0, len(words)))
        self.assertIsNone(book_marks.echo_target_span("", ["அரும்பெரும்"]))

    def test_joined_vowel_preserves_its_sound(self):
        words = "எண்கலந்த போகம்எலாம்"
        target = book_marks.graph_tamil("arutpa:4218")
        start, end = book_marks.echo_target_span(words, target)
        printed = book_marks.tamil_only(" ".join(target))
        self.assertEqual(printed[start:end], "எண்கலந்தபோகமெலாம்")
        self.assertIsNone(book_marks.echo_target_span(words, ["எண்கலந்த போகமேலாம்"]))

    def test_quotation_starts_after_connective(self):
        words = "இதற்கென் செய்கேன் வினையேனே"
        target = book_marks.graph_tamil("tiruvasagam:40")
        start, end = book_marks.echo_target_span(words, target)
        self.assertEqual(book_marks.tamil_only(" ".join(target))[start:end],
                         "ிதற்கென்செய்கேன்வினையேனே")
        for other in ("கற்றிதற்", "அமற்றிதற்", "மற்றுதற்"):
            self.assertIsNone(book_marks.echo_target_span(words, [other + " கென்செய்கேன் வினையேனே"]))

    def test_contracted_word_before_alaal(self):
        words = "கனகசபை நடுவே கண்டது"
        target = book_marks.graph_tamil("arutpa:4222")
        start, end = book_marks.echo_target_span(words, target)
        printed = book_marks.tamil_only(" ".join(target))
        self.assertEqual(printed[start:end], "கனகசபைநடுவேகண்டத")
        for ending in ("கண்டதலை", "கண்டதலாலயம்", "காணாதலால்"):
            self.assertIsNone(book_marks.echo_target_span(words, ["கனகசபை நடுவே", ending]))


if __name__ == "__main__":
    unittest.main()
