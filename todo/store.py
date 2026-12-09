"""JSON-backed storage for todo items."""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Task:
    id: int
    title: str
    done: bool = False


class TaskStore:
    def __init__(self, path: Path) -> None:
        self.path = Path(path)

    def load(self) -> list[Task]:
        if not self.path.exists():
            return []
        data = json.loads(self.path.read_text(encoding="utf-8"))
        return [Task(**item) for item in data]

    def save(self, tasks: list[Task]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = json.dumps([asdict(t) for t in tasks], indent=2, ensure_ascii=False)
        self.path.write_text(payload + "\n", encoding="utf-8")

    def add(self, title: str) -> Task:
        title = title.strip()
        if not title:
            raise ValueError("title must not be empty")
        tasks = self.load()
        task = Task(id=max((t.id for t in tasks), default=0) + 1, title=title)
        tasks.append(task)
        self.save(tasks)
        return task

    def _update(self, task_id: int, **changes) -> Task:
        tasks = self.load()
        for task in tasks:
            if task.id == task_id:
                for key, value in changes.items():
                    setattr(task, key, value)
                self.save(tasks)
                return task
        raise KeyError(task_id)

    def complete(self, task_id: int) -> Task:
        return self._update(task_id, done=True)

    def remove(self, task_id: int) -> Task:
        tasks = self.load()
        for i, task in enumerate(tasks):
            if task.id == task_id:
                del tasks[i]
                self.save(tasks)
                return task
        raise KeyError(task_id)

    def clear_done(self) -> int:
        tasks = self.load()
        remaining = [t for t in tasks if not t.done]
        self.save(remaining)
        return len(tasks) - len(remaining)
