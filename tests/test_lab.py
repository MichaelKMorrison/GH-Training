from datetime import date

from lab import core

PLAN = core.load_json("plan.json")
STATE = {"start_date": "2026-12-12", "extra_days": 0}


def test_plan_has_30_days_with_unique_ids():
    assert [d["day"] for d in PLAN["days"]] == list(range(1, 31))
    ids = [a["id"] for d in PLAN["days"] for a in d["activities"]]
    assert len(ids) == len(set(ids))


def test_day_number_starts_at_one():
    assert core.day_number(date(2026, 12, 12), date(2026, 12, 12)) == 1
    assert core.day_number(date(2026, 12, 12), date(2027, 1, 10)) == 30


def test_missed_items_come_first():
    body = core.build_body(PLAN, STATE, 3, ["d01-b"], "https://example.com/extend")
    assert body.index("Catch up first") < body.index("### Today")
    assert "missed from day 1" in body


def test_unticked_items_carry_over_and_ticked_ones_dont():
    body = core.build_body(PLAN, STATE, 1, [], "https://example.com/extend")
    assert core.unchecked_ids(body) == ["d01-a", "d01-b"]
    ticked = body.replace("- [ ] **Check you're being counted", "- [x] **Check you're being counted")
    assert core.unchecked_ids(ticked) == ["d01-b"]


def test_extend_link_and_new_total():
    body = core.build_body(PLAN, {**STATE, "extra_days": 2}, 5, [], "https://example.com/extend")
    assert "Day 5 of 32" in body
    assert "[Add 2 more days to my plan](https://example.com/extend)" in body


def test_catch_up_day_after_the_plan():
    body = core.build_body(PLAN, {**STATE, "extra_days": 2}, 31, ["d30-a"], "https://example.com/extend")
    assert "Catch-up day" in body and "missed from day 30" in body
