import re
from collections import Counter


def count_specific_word(text, search_word):
    """Counts the number of times a specific word appears in the text (case-insensitive)."""
    if not text or not search_word:
        return 0
    words = re.findall(r'\b\w+\b', text.lower())
    count = 0
    for word in words:
        if word == search_word.lower():
            count += 1
    return count


def identify_most_common_word(text):
    """Identifies and returns the most common word in the text using regex."""
    if not text:
        return None
    words = re.findall(r'\b\w+\b', text.lower())
    if not words:
        return None
    word_counts = Counter(words)
    most_common_word, _ = word_counts.most_common(1)[0]
    return most_common_word


def calculate_average_word_length(text):
    """Calculates and returns the average word length in the text as a float."""
    if not text:
        return 0.0
    words = re.findall(r'\b\w+\b', text)
    if not words:
        return 0.0

    total_length = 0
    index = 0
    while index < len(words):
        total_length += len(words[index])
        index += 1

    return float(total_length / len(words))


def count_paragraphs(text):
    """Counts and returns the number of paragraphs in the text as an integer."""
    if not text or not text.strip():
        return 0
    paragraphs = [p.strip() for p in re.split(r'\n\s*\n', text.strip()) if p.strip()]
    return len(paragraphs)


def count_sentences(text):
    """Counts and returns the number of sentences in the text as an integer."""
    if not text or not text.strip():
        return 0
    sentences = [s.strip() for s in re.split(r'[.!?]+', text.strip()) if s.strip()]
    return len(sentences)


def main():
    filename = "New_article.txt"

    try:
        with open(filename, "r", encoding="utf-8") as file:
            article_text = file.read()
    except FileNotFoundError:
        article_text = ""
        print(f"File '{filename}' not found. Please make sure the article file is in the same folder.")

    if article_text:
        print(f"Specific word count ('the'): {count_specific_word(article_text, 'the')}")
        print(f"Most common word: {identify_most_common_word(article_text)}")
        print(f"Average word length: {calculate_average_word_length(article_text):.2f}")
        print(f"Number of paragraphs: {count_paragraphs(article_text)}")
        print(f"Number of sentences: {count_sentences(article_text)}")
    else:
        print("No text available to analyze.")


if __name__ == "__main__":
    main() 