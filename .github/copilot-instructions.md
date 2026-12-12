# Copilot instructions for GH-Training

This repository is a practice space for building GitHub Copilot proficiency.
The sample app is `tasktracker`, a small Python command-line to-do list.

## Project facts
- Python 3.11 or newer. No third-party runtime dependencies.
- Tests use `pytest` and live in `tests/`. Run them with `python -m pytest -q`.
- Tasks are stored as JSON in `tasks.json` in the current folder (see `tasktracker/store.py`).
- The CLI entry point is `python -m tasktracker` (see `tasktracker/cli.py`).

## How to write code here
- Keep functions small and typed (use type hints on every function).
- Every new feature or bug fix comes with a test in `tests/`.
- Prefer the standard library. Ask before adding a dependency.
- User-facing messages are short, plain English sentences.

## When you open a pull request
- Title: what changed, in plain words.
- Body: a "Before" paragraph, an "After" paragraph, and how you tested it.
