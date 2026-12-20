# ai-co-os-practice

The B3 practice repo for ai-co-os live checks. It holds a tiny Python
package (`practice/`) and a pytest suite (`tests/`) so agents have a safe,
throwaway target to branch, edit, test and open PRs against.

## What's in the package

- `add` returns the sum of two values.
- `is_even` checks whether an integer is even.
- `clamp` limits a value to the inclusive range between a lower and an upper bound.
- `word_count` counts whitespace-separated words in text.
- `reverse_words` reverses the order of whitespace-separated words and joins them with single spaces.
- `median` returns the middle value of a non-empty collection of numbers in sorted order, averaging the two middle values when the count is even.

## Run the tests

```bash
pip install pytest
pytest
```

No dependencies beyond pytest.
