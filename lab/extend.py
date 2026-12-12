"""Add days to the plan when the learner opens an extend issue.

Run by .github/workflows/lab-extend.yml.
"""

import json
import os

from lab import core
from lab.github import call

ALLOWED = {"OWNER", "MEMBER", "COLLABORATOR"}


def main() -> None:
    repo = os.environ["GITHUB_REPOSITORY"]
    event = json.load(open(os.environ["GITHUB_EVENT_PATH"]))
    issue = event["issue"]
    number = issue["number"]

    if issue.get("author_association") not in ALLOWED:
        call("POST", f"/repos/{repo}/issues/{number}/comments",
             {"body": "Only people who work in this repo can extend the lab plan."})
        call("PATCH", f"/repos/{repo}/issues/{number}", {"state": "closed", "state_reason": "not_planned"})
        return

    plan, state = core.load_json("plan.json"), core.load_json("state.json")
    state["extra_days"] = state.get("extra_days", 0) + core.EXTEND_BY
    core.save_state(state)
    total = core.total_days(plan, state)
    call("POST", f"/repos/{repo}/issues/{number}/comments",
         {"body": f"Done. Your plan now runs {total} days, so you have {core.EXTEND_BY} more days to catch up."})
    call("PATCH", f"/repos/{repo}/issues/{number}", {"state": "closed"})


if __name__ == "__main__":
    main()
