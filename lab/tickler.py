"""Post today's lab issue. GitHub emails it to the learner because they're assigned.

Run daily by .github/workflows/lab-tickler.yml.
"""

import os
from datetime import date, datetime
from zoneinfo import ZoneInfo

from lab import core
from lab.github import call


def today_local() -> date:
    return datetime.now(ZoneInfo(os.environ.get("LAB_TIMEZONE", "America/Los_Angeles"))).date()


def main() -> None:
    repo = os.environ["GITHUB_REPOSITORY"]
    learner = os.environ.get("LAB_LEARNER") or os.environ["GITHUB_REPOSITORY_OWNER"]
    plan, state = core.load_json("plan.json"), core.load_json("state.json")
    today = today_local()

    if not state.get("start_date"):
        state["start_date"] = today.isoformat()
        core.save_state(state)
        print(f"Lab started on {today}")
    day = core.day_number(date.fromisoformat(state["start_date"]), today)

    open_daily = call("GET", f"/repos/{repo}/issues?state=open&labels={core.DAILY_LABEL}&per_page=100") or []
    if any(issue["title"].startswith(f"Lab day {day} ") for issue in open_daily):
        print(f"Day {day} is already posted")
        return

    missed = []
    for issue in sorted(open_daily, key=lambda i: i["number"]):
        missed += core.unchecked_ids(issue.get("body") or "")

    total = core.total_days(plan, state)
    if day > total and not missed:
        print(f"The {total}-day plan is finished")
        return

    extend_url = f"https://github.com/{repo}/issues/new?template=extend-lab.yml"
    body = core.build_body(plan, state, day, missed, extend_url)
    title = f"Lab day {day} of {total}: {core.theme_for(plan, day)}"
    if day > total:
        title = f"Lab day {day}: catch-up after your {total}-day plan"
    issue = call("POST", f"/repos/{repo}/issues", {
        "title": title, "body": body, "labels": [core.DAILY_LABEL], "assignees": [learner],
    })
    print(f"Posted {issue['html_url']}")

    for old in open_daily:
        call("POST", f"/repos/{repo}/issues/{old['number']}/comments",
             {"body": f"Anything unticked here moved to #{issue['number']}."})
        call("PATCH", f"/repos/{repo}/issues/{old['number']}", {"state": "closed"})


if __name__ == "__main__":
    main()
