"""Small, dependency-free helpers used by the B3 live checks."""


def add(a, b):
    """Return a + b."""
    return a + b


def is_even(n):
    """Return True if n is an even integer."""
    return n % 2 == 0


def clamp(value, low, high):
    """Limit value to the range [low, high]."""
    if low > high:
        raise ValueError("low must not be greater than high")
    return max(low, min(value, high))


def word_count(text):
    """Count whitespace-separated words in text."""
    return len(text.split())


def reverse_words(text):
    """Return the whitespace-separated words in reverse order, joined by spaces."""
    return " ".join(reversed(text.split()))
