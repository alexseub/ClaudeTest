"""Command-line interface: python -m todo <command>."""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from .store import TaskStore

DEFAULT_FILE = Path.home() / ".todo.json"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="todo", description="Simple todo list")
    parser.add_argument("--file", type=Path, help="path to the JSON data file")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="add a task")
    add.add_argument("title", nargs="+")

    lst = sub.add_parser("list", help="list tasks")
    lst.add_argument("--all", action="store_true", help="include completed tasks")

    for name, help_text in (("done", "mark a task as done"), ("remove", "delete a task")):
        p = sub.add_parser(name, help=help_text)
        p.add_argument("id", type=int)

    sub.add_parser("clear", help="delete all completed tasks")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    path = args.file or Path(os.environ.get("TODO_FILE", DEFAULT_FILE))
    store = TaskStore(path)

    try:
        if args.command == "add":
            task = store.add(" ".join(args.title))
            print(f"Added #{task.id}: {task.title}")
        elif args.command == "list":
            tasks = [t for t in store.load() if args.all or not t.done]
            if not tasks:
                print("No tasks.")
            for t in tasks:
                print(f"[{'x' if t.done else ' '}] #{t.id} {t.title}")
        elif args.command == "done":
            task = store.complete(args.id)
            print(f"Completed #{task.id}: {task.title}")
        elif args.command == "remove":
            task = store.remove(args.id)
            print(f"Removed #{task.id}: {task.title}")
        elif args.command == "clear":
            print(f"Cleared {store.clear_done()} completed task(s).")
    except KeyError as exc:
        print(f"error: no task with id {exc.args[0]}", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
