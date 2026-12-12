"""Read and write tasks in a JSON file."""
from __future__ import annotations

import json
from pathlib import Path

DEFAULT_PATH = Path("tasks.json")


def load_tasks(path: Path = DEFAULT_PATH) -> list[dict]:
    """Return all tasks, or an empty list if the file doesn't exist."""
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_tasks(tasks: list[dict], path: Path = DEFAULT_PATH) -> None:
    """Write all tasks to the file."""
    path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def add_task(title: str, path: Path = DEFAULT_PATH) -> dict:
    """Add a task with the given title and return it."""
    title = title.strip()
    if not title:
        raise ValueError("A task needs a title.")
    tasks = load_tasks(path)
    next_id = max((t["id"] for t in tasks), default=0) + 1
    task = {"id": next_id, "title": title, "done": False}
    tasks.append(task)
    save_tasks(tasks, path)
    return task


def complete_task(task_id: int, path: Path = DEFAULT_PATH) -> dict:
    """Mark a task as done and return it."""
    tasks = load_tasks(path)
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks, path)
            return task
    raise ValueError(f"There is no task with id {task_id}.")
