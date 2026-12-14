"""Analyze a plain-text news article and report basic text statistics.

Usage:
    python new_analyzer.py [article.txt]

If no filename is given, ``New_article.txt`` in the current directory is used.
"""

from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path

DEFAULT_ARTICLE = "New_article.txt"

# A "word" is a run of word characters (letters, digits, underscore).
WORD_RE = re.compile(r"\b\w+\b", re.UNICODE)

# Paragraphs are separated by a blank line (possibly containing whitespace).
PARAGRAPH_RE = re.compile(r"\n\s*\n")

# Abbreviations whose trailing period must not be treated as a sentence end.
_ABBREVIATIONS = (
    "mr", "mrs", "ms", "dr", "prof", "sr", "jr", "st",
    "inc", "ltd", "co", "corp", "vs", "etc", "e.g", "i.e",
    "u.s", "a.m", "p.m",
)
_ABBREVIATION_RE = re.compile(
    r"\b(?:" + "|".join(sorted((re.escape(a) for a in _ABBREVIATIONS), key=len, reverse=True)) + r")\.",
    re.IGNORECASE,
)
_DECIMAL_POINT_RE = re.compile(r"(?<=\d)\.(?=\d)")
_TRAILING_QUOTES_RE = re.compile(r"""([.!?])([”’"')]+)(?=\s|$)""")
_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")

# Placeholder that keeps protected periods out of the sentence splitter.
_PROTECTED_PERIOD = "\u2024"


def _words(text: str) -> list[str]:
    """Return all word tokens in *text*, preserving their original case."""
    return WORD_RE.findall(text)


def _protect_periods(text: str) -> str:
    """Hide periods that do not end a sentence, e.g. ``Inc.`` or ``3.14``."""
    text = _ABBREVIATION_RE.sub(
        lambda match: match.group(0).replace(".", _PROTECTED_PERIOD), text
    )
    return _DECIMAL_POINT_RE.sub(_PROTECTED_PERIOD, text)


def count_specific_word(text: str, search_word: str) -> int:
    """Count case-insensitive whole-word occurrences of *search_word* in *text*."""
    if not text or not search_word:
        return 0
    return _words(text.lower()).count(search_word.lower())


def identify_most_common_word(text: str) -> str | None:
    """Return the most frequently occurring word in *text*, or ``None`` if empty."""
    words = _words(text.lower())
    if not words:
        return None
    return Counter(words).most_common(1)[0][0]


def calculate_average_word_length(text: str) -> float:
    """Return the average length of the words in *text* (``0.0`` if empty)."""
    words = _words(text)
    if not words:
        return 0.0
    return sum(len(word) for word in words) / len(words)


def count_paragraphs(text: str) -> int:
    """Return the number of blank-line-separated paragraphs in *text*."""
    if not text or not text.strip():
        return 0
    return len([p for p in PARAGRAPH_RE.split(text.strip()) if p.strip()])


def count_sentences(text: str) -> int:
    """Return the number of sentences in *text*.

    Periods inside common abbreviations (``Inc.``, ``Dr.``) and decimal
    numbers (``3.14``) are ignored, and closing quotation marks stay attached
    to the sentence they end. Headings without terminal punctuation are not
    counted as sentences.
    """
    if not text or not text.strip():
        return 0

    cleaned = _protect_periods(text)
    cleaned = _TRAILING_QUOTES_RE.sub(r"\1", cleaned)
    sentences = [s for s in _SENTENCE_SPLIT_RE.split(cleaned) if s.strip()]
    return len(sentences)


def read_article(filename: str) -> str:
    """Read and return *filename*, stripping any UTF-8 byte-order mark.

    ``utf-8-sig`` only removes a BOM at byte 0, so any leftover BOM character
    is removed explicitly (some editors write whitespace before the BOM).
    """
    return Path(filename).read_text(encoding="utf-8-sig").replace("\ufeff", "")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Report statistics for a news article.")
    parser.add_argument(
        "filename",
        nargs="?",
        default=DEFAULT_ARTICLE,
        help=f"article to analyze (default: {DEFAULT_ARTICLE})",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Run the analyzer and print its report. Returns a process exit code."""
    args = parse_args(argv)

    try:
        article_text = read_article(args.filename)
    except FileNotFoundError:
        print(
            f"File '{args.filename}' not found. "
            "Please make sure the article file is in the same folder."
        )
        print("No text available to analyze.")
        return 1
    except OSError as error:
        print(f"Could not read '{args.filename}': {error}")
        return 1

    if not article_text.strip():
        print("No text available to analyze.")
        return 0

    print(f"Specific word count ('the'): {count_specific_word(article_text, 'the')}")
    print(f"Most common word: {identify_most_common_word(article_text)}")
    print(f"Average word length: {calculate_average_word_length(article_text):.2f}")
    print(f"Number of paragraphs: {count_paragraphs(article_text)}")
    print(f"Number of sentences: {count_sentences(article_text)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
