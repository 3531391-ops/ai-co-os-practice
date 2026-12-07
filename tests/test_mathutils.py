import pytest

from practice.mathutils import add, clamp, is_even, reverse_words, word_count


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_is_even():
    assert is_even(4)
    assert not is_even(7)


def test_clamp():
    assert clamp(5, 0, 10) == 5
    assert clamp(-3, 0, 10) == 0
    assert clamp(42, 0, 10) == 10


def test_clamp_rejects_bad_range():
    with pytest.raises(ValueError):
        clamp(1, 10, 0)


def test_word_count():
    assert word_count("the quick brown fox") == 4
    assert word_count("   ") == 0


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("the quick brown fox", "fox brown quick the"),
        ("", ""),
        ("   ", ""),
        ("  the   quick brown  ", "brown quick the"),
    ],
)
def test_reverse_words(text, expected):
    assert reverse_words(text) == expected
