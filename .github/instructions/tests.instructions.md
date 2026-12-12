---
applyTo: "tests/**"
---
# Test conventions
- One behavior per test; name tests `test_<what>_<expected>`.
- Use the `tmp_path` fixture for any file the code writes, so tests never touch the real `tasks.json`.
- Cover the happy path and at least one error case.
