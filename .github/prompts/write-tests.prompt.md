---
description: Write pytest tests for the selected code or file
agent: agent
---
Write pytest tests for ${file} (or the current selection).

1. Read the code and list the behaviors worth testing, including error cases.
2. Add the tests to the matching file in `tests/`, following `.github/instructions/tests.instructions.md`.
3. Run `python -m pytest -q` and fix any test you wrote that fails for the wrong reason.
4. Summarize what you covered and anything you left out.
