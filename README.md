# GH-Training

used to learn GitHub

This repo is a practice space for reaching the **Proficient** level of
[GitHub Copilot Verified Proficiency](https://learn.github.com/proficiencies/copilot/).
GitHub scores the level from your Copilot activity over the **last 30 days**, updated daily,
looking for breadth, depth and consistency across GitHub.com, your IDE, the CLI and mobile.

## What's here

| Path | What it practices |
|------|-------------------|
| `tasktracker/`, `tests/` | A tiny Python to-do CLI to build on with Copilot |
| `practice/issues.md` | Seven small issues, each paired with a Copilot surface |
| `.github/copilot-instructions.md` | Repository-wide custom instructions |
| `.github/instructions/*.instructions.md` | Path-specific instructions (Python files, tests) |
| `.github/prompts/*.prompt.md` | Prompt files you run as slash commands in VS Code chat (`/write-tests`, `/explain-code`, `/review-changes`) |
| `.github/agents/*.agent.md` | Custom agents: `test-specialist` and `planner` |
| `.github/skills/add-cli-command/SKILL.md` | An agent skill Copilot loads when adding CLI commands |
| `.github/workflows/copilot-setup-steps.yml` | Environment setup for the Copilot cloud agent |
| `.vscode/mcp.json` | The GitHub MCP server, for VS Code agent mode |

The cloud agent reads the custom agents, skills and setup steps from the **default branch**,
so merge this branch before assigning issues to Copilot on GitHub.com.

## Run it

```bash
python -m tasktracker add "Buy milk"
python -m tasktracker list
python -m tasktracker done 1
python -m pip install pytest && python -m pytest -q
```

## Commands

| Command | What it does |
|---------|--------------|
| `add "<title>"` | Adds a task |
| `list` | Lists all tasks |
| `done <id>` | Marks a task as done |

## 30-day lab

The [30-day GitHub Copilot lab](lab/README.md) posts a to-do issue each morning, carries missed activities forward, and lets the learner add 2 more days with one link.
