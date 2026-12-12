# Practice issues

Each one is small and real. Create them as GitHub issues (try asking Copilot Chat on
GitHub.com to create them for you), then work each one with a different Copilot surface
so you cover the features GitHub's Proficient level lists.

| # | Issue | Suggested surface |
|---|-------|-------------------|
| 1 | Add a `delete <id>` command | Assign the issue to Copilot (cloud agent) on GitHub.com |
| 2 | Add a `--done` / `--open` filter to `list` | VS Code agent mode, using the `add-cli-command` skill |
| 3 | Add `tests/test_cli.py` covering every command | The `test-specialist` custom agent |
| 4 | Add due dates (`add "title" --due 2027-01-15`) and show overdue tasks first | Start with the `planner` agent, then implement in agent mode |
| 5 | Handle a corrupted `tasks.json` with a friendly error | Inline chat (Ctrl+I) on `load_tasks`, then `/write-tests` |
| 6 | Add an `edit <id> "new title"` command | Copilot CLI in a terminal |
| 7 | Add a GitHub Actions workflow that runs pytest on every PR | Copilot Chat on GitHub.com, then review the PR with Copilot |

## Issue texts to paste

**1. Add a delete command**
Users can't remove a task. Add `python -m tasktracker delete <id>` that removes the task
and prints "Deleted: <title>". Show a friendly error for an unknown id. Include tests.

**2. Filter the list**
Add `--done` and `--open` flags to `list` so users can see only finished or unfinished tasks.
Using both flags is an error. Include tests.

**3. Test the CLI**
There are no tests for `tasktracker/cli.py`. Add `tests/test_cli.py` that calls `main()` with
arguments and checks the output and exit code for every command, using `tmp_path` and
`monkeypatch.chdir` so tests never touch a real `tasks.json`.

**4. Due dates**
Let `add` take an optional `--due YYYY-MM-DD`. `list` shows the due date and puts overdue
open tasks first. Reject invalid dates with a clear message. Include tests.

**5. Corrupted file**
If `tasks.json` isn't valid JSON, every command crashes with a traceback. Show
"Error: tasks.json is damaged. Fix or delete it." instead and exit with code 1. Include a test.

**6. Edit a task's title**
Add `python -m tasktracker edit <id> "new title"`. Reject blank titles. Include tests.

**7. CI for pull requests**
Add `.github/workflows/tests.yml` that runs `python -m pytest -q` on Python 3.11 and 3.12
for every pull request.
