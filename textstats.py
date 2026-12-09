"""Small text statistics helpers."""


def word_count(text):
    """Return the number of words in text (words are separated by whitespace)."""
    return len(text.split())


def average_word_length(text):
    """Return the average word length, or 0.0 for empty text."""
    words = text.split()
    if not words:
        return 0.0
    return sum(len(word) for word in words) / len(words)
