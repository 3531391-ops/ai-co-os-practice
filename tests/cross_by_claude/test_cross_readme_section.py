import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
README = (ROOT / "README.md").read_text()
FUNCS = ["add", "is_even", "clamp", "word_count", "reverse_words", "median"]


def _section():
    m = re.search(r"^## What's in the package\n(.*?)(?=^## )", README, re.S | re.M)
    assert m, "section missing"
    return m.group(1)


def test_heading_order():
    i = README.index("## What's in the package")
    j = README.index("## Run the tests")
    assert 0 < i < j
    assert README[:i].strip().startswith("# ")


def test_one_bullet_per_function():
    bullets = [l for l in _section().splitlines() if l.startswith("- ")]
    assert len(bullets) == len(FUNCS)
    for name, line in zip(FUNCS, bullets):
        assert line.startswith(f"- `{name}`")


def test_functions_exist():
    import practice.mathutils as m
    for name in FUNCS:
        assert callable(getattr(m, name))
