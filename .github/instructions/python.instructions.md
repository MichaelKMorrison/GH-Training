---
applyTo: "**/*.py"
---
# Python style for this repo
- Use type hints and `from __future__ import annotations` at the top of new modules.
- Use `pathlib.Path` for file paths, never string concatenation.
- Raise `ValueError` with a clear message for bad user input; the CLI turns it into a friendly error.
- Docstrings: one short line saying what the function does.
