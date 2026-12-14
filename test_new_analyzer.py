"""Tests for new_analyzer.py."""

import unittest
from pathlib import Path

import new_analyzer as analyzer

SAMPLE_PATH = Path(__file__).with_name("New_article.txt")


class SpecificWordCountTests(unittest.TestCase):
    def test_counts_whole_words_case_insensitively(self):
        text = "The cat and the hat sat on THE mat, but there was no theorem."
        self.assertEqual(analyzer.count_specific_word(text, "the"), 3)
        self.assertEqual(analyzer.count_specific_word(text, "THE"), 3)

    def test_does_not_match_substrings(self):
        self.assertEqual(analyzer.count_specific_word("there theorem other", "the"), 0)

    def test_empty_inputs(self):
        self.assertEqual(analyzer.count_specific_word("", "the"), 0)
        self.assertEqual(analyzer.count_specific_word("some text", ""), 0)


class MostCommonWordTests(unittest.TestCase):
    def test_returns_most_common_word(self):
        self.assertEqual(analyzer.identify_most_common_word("apple pie apple"), "apple")

    def test_empty_text_returns_none(self):
        self.assertIsNone(analyzer.identify_most_common_word(""))
        self.assertIsNone(analyzer.identify_most_common_word("   !!!   "))


class AverageWordLengthTests(unittest.TestCase):
    def test_average_length(self):
        self.assertAlmostEqual(analyzer.calculate_average_word_length("one two three"), 11 / 3)

    def test_empty_text_returns_zero(self):
        self.assertEqual(analyzer.calculate_average_word_length(""), 0.0)
        self.assertEqual(analyzer.calculate_average_word_length(" ,. "), 0.0)


class ParagraphCountTests(unittest.TestCase):
    def test_counts_blank_line_separated_blocks(self):
        text = "First paragraph.\n\nSecond paragraph.\n\n\nThird paragraph."
        self.assertEqual(analyzer.count_paragraphs(text), 3)

    def test_ignores_extra_whitespace(self):
        text = "  First.  \n \n  Second.  "
        self.assertEqual(analyzer.count_paragraphs(text), 2)

    def test_empty_text(self):
        self.assertEqual(analyzer.count_paragraphs(""), 0)
        self.assertEqual(analyzer.count_paragraphs("   \n\n  "), 0)


class SentenceCountTests(unittest.TestCase):
    def test_simple_sentences(self):
        self.assertEqual(analyzer.count_sentences("One. Two! Three?"), 3)

    def test_abbreviations_are_not_sentence_ends(self):
        text = "ACME Inc. announced a new pie. Dr. Smith agreed!"
        self.assertEqual(analyzer.count_sentences(text), 2)

    def test_decimal_numbers_are_not_sentence_ends(self):
        self.assertEqual(analyzer.count_sentences("Pi is roughly 3.14. It is useful."), 2)

    def test_closing_quotes_stay_with_their_sentence(self):
        text = 'He said, "It works." Then he left.'
        self.assertEqual(analyzer.count_sentences(text), 2)

    def test_empty_text(self):
        self.assertEqual(analyzer.count_sentences(""), 0)
        self.assertEqual(analyzer.count_sentences("  \n\n "), 0)


class SampleArticleTests(unittest.TestCase):
    """Regression tests for the bundled article."""

    @classmethod
    def setUpClass(cls):
        cls.text = analyzer.read_article(str(SAMPLE_PATH))

    def test_read_strips_byte_order_mark(self):
        self.assertNotIn("\ufeff", self.text)
        self.assertTrue(self.text.strip().startswith("ACME Inc."))

    def test_specific_word_count(self):
        self.assertEqual(analyzer.count_specific_word(self.text, "the"), 54)

    def test_most_common_word(self):
        self.assertEqual(analyzer.identify_most_common_word(self.text), "the")

    def test_average_word_length(self):
        self.assertAlmostEqual(analyzer.calculate_average_word_length(self.text), 5.22, places=2)

    def test_paragraph_count(self):
        self.assertEqual(analyzer.count_paragraphs(self.text), 19)

    def test_sentence_count_ignores_abbreviations(self):
        self.assertEqual(analyzer.count_sentences(self.text), 37)


if __name__ == "__main__":
    unittest.main()
