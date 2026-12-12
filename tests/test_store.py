from pathlib import Path

import pytest

from tasktracker import store


def test_add_task_assigns_increasing_ids(tmp_path: Path) -> None:
    path = tmp_path / "tasks.json"
    first = store.add_task("Buy milk", path)
    second = store.add_task("Walk dog", path)
    assert (first["id"], second["id"]) == (1, 2)


def test_add_task_rejects_blank_title(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        store.add_task("   ", tmp_path / "tasks.json")


def test_complete_task_marks_done(tmp_path: Path) -> None:
    path = tmp_path / "tasks.json"
    store.add_task("Buy milk", path)
    assert store.complete_task(1, path)["done"] is True
