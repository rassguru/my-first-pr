# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project purpose

This is a practice sandbox for learning the GitHub PR workflow (clone, branch, commit, open a PR) — see README.md. The code itself is a small collection of independent, self-contained finance/math utility modules with no shared state or dependencies between them.

## Commands

Run all tests:
```
pytest tests/
```

Run a single test file:
```
pytest tests/test_calculator.py
```

Run a single test:
```
pytest tests/test_calculator.py::test_divide_by_zero
```

There is no build step, linter, or CI configuration in this repo. There is no `requirements.txt` or `pyproject.toml`; the only external dependency is `pytest`.

## Architecture

- `src/` — each module is a flat set of pure, standalone functions (no classes, no imports between `src/` modules): `calculator.py` (basic arithmetic), `budget.py` (expense/budget totals), `investment.py` (compound interest / future value), `revenue.py` (profit margin / break-even).
- `tests/` — one test file per `src/` module, named `test_<module>.py`, using plain `assert` statements (pytest style, not unittest).
- Tests are not run as an installed package: each test file manually adds `src/` to `sys.path` via `sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))` before importing. Follow this same pattern if adding a new module + test file pair.
