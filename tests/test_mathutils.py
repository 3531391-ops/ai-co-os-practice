import pytest

from practice.mathutils import add, clamp, is_even, median, reverse_words, word_count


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


def test_median_odd_and_even():
    assert median([3, 1, 2]) == 2
    assert median([4, 1, 3, 2]) == 2.5
    assert median([1.5, 2.5]) == 2.0
    assert median([7]) == 7


def test_median_does_not_mutate_input():
    data = [3, 1, 2]
    median(data)
    assert data == [3, 1, 2]


def test_median_empty_raises_value_error():
    with pytest.raises(ValueError, match="empty"):
        median([])


def test_median_no_overflow():
    assert median([1.5e308, 1.5e308]) == 1.5e308
    assert median([1.7e308, 1.6e308]) == pytest.approx(1.65e308)
    assert median([-1.7e308, 1.7e308]) == 0
