"""Pure logic for the lab, kept free of network calls so it can be tested."""

import json
import re
from datetime import date
from pathlib import Path

LAB_DIR = Path(__file__).parent
EXTEND_BY = 2
DAILY_LABEL = "lab-daily"
EXTEND_LABEL = "lab-extend"

def load_json(name: str) -> dict:
    return json.loads((LAB_DIR / name).read_text())


def save_state(state: dict) -> None:
    (LAB_DIR / "state.json").write_text(json.dumps(state, indent=2) + "\n")


def day_number(start: date, today: date) -> int:
    """Day 1 is the start date."""
    return (today - start).days + 1


def total_days(plan: dict, state: dict) -> int:
    return plan["length_days"] + state.get("extra_days", 0)


def activities_for(plan: dict, day: int) -> list[dict]:
    for entry in plan["days"]:
        if entry["day"] == day:
            return entry["activities"]
    return []


def theme_for(plan: dict, day: int) -> str:
    for entry in plan["days"]:
        if entry["day"] == day:
            return entry["theme"]
    return "Catch-up day"


def todo_line(activity: dict, from_day: int | None = None) -> str:
    missed = f" _(missed from day {from_day})_" if from_day else ""
    return (
        f"- [ ] **{activity['title']}**{missed} · {activity['feature']} · `{activity['repo']}`  \n"
        f"  {activity['steps']} <!-- lab:{activity['id']} -->"
    )


def unchecked_ids(body: str) -> list[str]:
    """Return the ids of to-do items that are still unchecked, in order.

    An item starts with a "- [ ]" or "- [x]" line, and its id marker sits on
    that line or the indented line under it.
    """
    ids = []
    checked = None
    for line in body.splitlines():
        box = re.match(r"^\s*[-*] \[( |x|X)\]", line)
        if box:
            checked = box.group(1) != " "
        marker = re.search(r"<!-- lab:(d\d\d-[a-z]) -->", line)
        if marker and checked is False:
            ids.append(marker.group(1))
        if marker:
            checked = None
    return ids


def find_activity(plan: dict, activity_id: str) -> tuple[int, dict] | None:
    for entry in plan["days"]:
        for activity in entry["activities"]:
            if activity["id"] == activity_id:
                return entry["day"], activity
    return None


def build_body(plan: dict, state: dict, day: int, missed_ids: list[str], extend_url: str) -> str:
    total = total_days(plan, state)
    lines = [f"**Day {day} of {total}: {theme_for(plan, day)}**", ""]
    seen = set()
    missed = []
    for activity_id in missed_ids:
        found = find_activity(plan, activity_id)
        if found and activity_id not in seen:
            seen.add(activity_id)
            missed.append(todo_line(found[1], from_day=found[0]))
    if missed:
        lines += ["### Catch up first", *missed, ""]
    today = [todo_line(a) for a in activities_for(plan, day) if a["id"] not in seen]
    if today:
        lines += ["### Today", *today, ""]
    elif not missed:
        lines += ["Nothing new today. Use the time to repeat a lab you found hard.", ""]
    lines += [
        "Tick each box when you finish it. Anything left unticked moves to the top of tomorrow's list.",
        "",
        f"Need more time? [Add {EXTEND_BY} more days to my plan]({extend_url})",
    ]
    return "\n".join(lines)
