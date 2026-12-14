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


def median(values):
    """Return the median of a non-empty list of numbers.

    For an even count, returns the average of the two middle values.
    The input is not modified. Raises ValueError if values is empty.
    """
    ordered = sorted(values)
    n = len(ordered)
    if n == 0:
        raise ValueError("median() requires a non-empty list of values; got an empty input")
    mid = n // 2
    if n % 2 == 1:
        return ordered[mid]
    a, b = ordered[mid - 1], ordered[mid]
    if (a <= 0) != (b <= 0):
        # Opposite signs: the sum cannot overflow.
        return (a + b) / 2
    # Same sign: b - a cannot overflow, so avoid summing two huge values.
    return a + (b - a) / 2
