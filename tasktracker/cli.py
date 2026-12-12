"""Command-line interface for tasktracker."""
from __future__ import annotations

import argparse
import sys

from tasktracker import store


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser with all subcommands."""
    parser = argparse.ArgumentParser(prog="tasktracker", description="A tiny to-do list.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add = subparsers.add_parser("add", help="Add a task")
    add.add_argument("title", help="What needs doing")

    subparsers.add_parser("list", help="List all tasks")

    done = subparsers.add_parser("done", help="Mark a task as done")
    done.add_argument("id", type=int, help="The task's id")

    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the CLI and return an exit code."""
    args = build_parser().parse_args(argv)
    try:
        if args.command == "add":
            task = store.add_task(args.title)
            print(f"Added task {task['id']}: {task['title']}")
        elif args.command == "list":
            tasks = store.load_tasks()
            if not tasks:
                print("No tasks yet.")
            for task in tasks:
                mark = "x" if task["done"] else " "
                print(f"[{mark}] {task['id']}. {task['title']}")
        elif args.command == "done":
            task = store.complete_task(args.id)
            print(f"Done: {task['title']}")
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0
