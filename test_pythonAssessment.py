import pythonAssessment as pa


def test_count_specific_word_basic():
    assert pa.count_specific_word("The cat and the hat sat on THE mat.", "the") == 3


def test_count_specific_word_boundaries():
    assert pa.count_specific_word("there theorem other the", "the") == 1


def test_count_specific_word_empty():
    assert pa.count_specific_word("", "word") == 0
    assert pa.count_specific_word("hello world", "") == 0
    assert pa.count_specific_word("", "") == 0


def test_identify_most_common_word():
    assert pa.identify_most_common_word("Apple banana apple pear banana apple") == "apple"


def test_identify_most_common_word_none():
    assert pa.identify_most_common_word("") is None
    assert pa.identify_most_common_word("!!! ???") is None


def test_calculate_average_word_length():
    # "Hi!" -> "Hi" (2), "world." -> "world" (5) => 3.5
    assert pa.calculate_average_word_length("Hi! world.") == 3.5


def test_calculate_average_word_length_empty():
    assert pa.calculate_average_word_length("") == 0.0
    assert pa.calculate_average_word_length("... !!!") == 0.0


def test_count_paragraphs():
    text = "Para one.\n\nPara two.\n\nPara three."
    assert pa.count_paragraphs(text) == 3


def test_count_paragraphs_empty():
    assert pa.count_paragraphs("") == 1
    assert pa.count_paragraphs("   ") == 1


def test_count_sentences():
    assert pa.count_sentences("Hello world. How are you? I am fine!") == 3


def test_count_sentences_empty():
    assert pa.count_sentences("") == 1
    assert pa.count_sentences("   \n") == 1
