import re
from collections import Counter


def count_specific_word(text, search_word):
    """Return the number of exact word matches for search_word in text (case-insensitive)."""
    if not text or not search_word:
        return 0

    # Use regex word boundaries for exact whole-word matches (case-insensitive).
    pattern = r'\b' + re.escape(str(search_word).lower()) + r'\b'
    matches = re.findall(pattern, str(text).lower())
    count = 0
    for _match in matches:
        count += 1
    return count


def identify_most_common_word(text):
    """Return the most common word in text, or None if text is empty."""
    if not text or not str(text).strip():
        return None

    words = re.findall(r'\b\w+\b', str(text).lower())
    if not words:
        return None

    word_counts = Counter(words)
    most_common = word_counts.most_common(1)
    if most_common:
        return most_common[0][0]
    else:
        return None


def calculate_average_word_length(text):
    """Return the average word length as a float, excluding punctuation."""
    if not text or not str(text).strip():
        return 0.0

    # Split into words and exclude punctuation characters.
    raw_words = str(text).split()
    cleaned_words = []
    for word in raw_words:
        cleaned = re.sub(r'[^A-Za-z0-9]', '', word)
        if cleaned:
            cleaned_words.append(cleaned)

    if not cleaned_words:
        return 0.0

    total_length = 0
    for word in cleaned_words:
        total_length += len(word)

    average_length = float(total_length) / float(len(cleaned_words))
    return average_length


def count_paragraphs(text):
    """Return the number of paragraphs in text, separated by double newlines (\n\n)."""
    if text is None or str(text).strip() == "":
        return 1

    text = str(text)
    # Split on double newlines.
    blocks = text.split("\n\n")
    paragraphs = []
    for block in blocks:
        if block.strip():
            paragraphs.append(block)
    if len(paragraphs) == 0:
        return 1
    return len(paragraphs)


def count_sentences(text):
    """Return the number of sentences in text, split on sentence-ending punctuation."""
    if not text or not str(text).strip():
        return 1

    # Split on one or more sentence-ending punctuation marks.
    parts = re.split(r'[.!?]+', str(text))
    sentences = []
    for part in parts:
        cleaned = part.strip()
        if cleaned:
            sentences.append(cleaned)

    if len(sentences) == 0:
        return 1
    else:
        return len(sentences)


if __name__ == "__main__":
    # Simple interactive menu for manual testing.
    sample_text = ""

    while True:
        print("\nNews Article Analyzer")
        print("1. Enter/load text")
        print("2. Count a specific word")
        print("3. Identify most common word")
        print("4. Calculate average word length")
        print("5. Count paragraphs")
        print("6. Count sentences")
        print("7. Exit")

        choice = input("Select an option (1-7): ").strip()

        if choice == "1":
            print("Enter/paste your text. Finish with an empty line:")
            lines = []
            while True:
                line = input()
                if line == "":
                    break
                lines.append(line)
            sample_text = "\n".join(lines)
            if sample_text.strip():
                print("Text loaded.")
            else:
                print("No text entered.")
        elif choice == "2":
            search_word = input("Enter the word to count: ").strip()
            print("Count:", count_specific_word(sample_text, search_word))
        elif choice == "3":
            print("Most common word:", identify_most_common_word(sample_text))
        elif choice == "4":
            print("Average word length:", calculate_average_word_length(sample_text))
        elif choice == "5":
            print("Paragraphs:", count_paragraphs(sample_text))
        elif choice == "6":
            print("Sentences:", count_sentences(sample_text))
        elif choice == "7":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Please choose 1-7.")
