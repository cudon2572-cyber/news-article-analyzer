# News Article Analyzer

A small Python program that reads a plain-text news article and reports:

- how many times a specific word appears (case-insensitive, whole-word),
- the most common word,
- the average word length,
- the number of paragraphs,
- the number of sentences.

It uses only the Python standard library.

## Files

| File | Purpose |
| --- | --- |
| `new_analyzer.py` | The analyzer and command-line entry point. |
| `New_article.txt` | Sample article used by the lab. |
| `test_new_analyzer.py` | Unit and regression tests. |

## Usage

```bash
python3 new_analyzer.py                 # analyzes New_article.txt
python3 new_analyzer.py article.txt     # analyzes another file
```

Example output for the bundled article:

```text
Specific word count ('the'): 54
Most common word: the
Average word length: 5.22
Number of paragraphs: 19
Number of sentences: 37
```

If the file cannot be read, the program prints a helpful message and exits
with a non-zero status code.

## Tests

```bash
python3 -m unittest -v test_new_analyzer
```

## Implementation notes

- Text is read as UTF-8 and any byte-order mark is removed.
- Words are matched with the regex `\b\w+\b`, so `the` does not match `there`.
- Sentence counting ignores periods in common abbreviations (`Inc.`, `Dr.`)
  and decimal numbers (`3.14`), and keeps closing quotation marks attached to
  the sentence they end.
- Empty input is handled safely by every public function.
