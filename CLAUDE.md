# CLAUDE.md — ai-co-os-practice (for Claude Code)

**Owner-controlled.** Only Dave changes this file. Don't edit it. AI Co-OS contract v1.14 makes it a protected path.

## What this repo is

A tiny, throwaway Python practice repo for AI Co-OS live checks. AI Co-OS (repo `3531391-ops/ai-co-os`) runs coding tasks against it:
- One CLI builds a change in a sandbox and the other reviews it.
- Core opens a pull request, and only Dave merges.

What's in it:
- `practice/`: a small package (`mathutils.py`).
- `tests/`: its pytest suite.
- `pytest.ini`.
- No dependencies beyond pytest.

## Rules

1. **No secrets anywhere.** No keys or tokens in code, tests, commits or output. Test values must be obviously fake.
2. **Builder:** change only the task's allowed paths.
3. **Reviewer:**
   - Write cross tests only in `tests/cross_by_claude/`, at least one before your verdict.
   - Judge only against the task's stated requirements and acceptance criteria.
   - Request changes only for an unmet stated requirement, failing tests or an unsafe change.
   - Put anything else at the end, starting with `Suggestion (non-blocking):`.
4. **Building with review feedback:** `Suggestion (non-blocking):` items are optional. Every blocking reason must be fixed.
5. **Never edit protected paths:** `.github/`, anything under `.git`, `.gitmodules`, `.gitattributes`, `AGENTS.md` and `CLAUDE.md`. Never edit tests you didn't write.
6. **Never push to `main`.** Never force-push.

## Tests

The repo is tiny, so the whole suite is also the scoped run:
```bash
python -m pytest -q -p no:cacheprovider
```
In AI Co-OS, the final test runs offline in a clean sandbox with the task's test command.

## Where things are

The rules come from `CONTRACT.md` in `3531391-ops/ai-co-os` (C-13 to C-19). Notes go in that repo's `HANDOFF.md`. `AGENTS.md` here is the same guide for Codex.
