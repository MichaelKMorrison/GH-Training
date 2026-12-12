---
name: add-cli-command
description: How to add a new subcommand to the tasktracker CLI. Use this when asked to add a command, flag or option to tasktracker.
---
# Adding a tasktracker subcommand

1. Add the storage logic as a function in `tasktracker/store.py` (typed, with a one-line docstring).
2. Register the subcommand in `build_parser()` in `tasktracker/cli.py` with `subparsers.add_parser(...)`.
3. Handle it in `main()`; print a short confirmation sentence on success.
4. Add tests for the store function in `tests/test_store.py` and for the CLI in `tests/test_cli.py`.
5. Add the command to the "Commands" table in `README.md`.
6. Run `python -m pytest -q` and make sure everything passes.
