import json
import os
from threading import Lock
from typing import Optional


class TaskStore:
    def __init__(self, path: str):
        self.path = path
        self._lock = Lock()
        if not os.path.exists(self.path):
            self._write({"next_id": 1, "tasks": []})

    def _read(self) -> dict:
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write(self, data: dict) -> None:
        tmp = self.path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        os.replace(tmp, self.path)

    def list_tasks(self) -> list[dict]:
        with self._lock:
            return self._read()["tasks"]

    def add(self, title: str, due_date: Optional[str] = None) -> dict:
        title = title.strip()
        if not title:
            raise ValueError("title is required")
        with self._lock:
            data = self._read()
            task = {
                "id": data["next_id"],
                "title": title,
                "done": False,
                "due_date": due_date or None,
            }
            data["tasks"].append(task)
            data["next_id"] += 1
            self._write(data)
            return task

    def update(self, task_id: int, **fields) -> dict:
        allowed = {"title", "done", "due_date"}
        with self._lock:
            data = self._read()
            for t in data["tasks"]:
                if t["id"] == task_id:
                    for k, v in fields.items():
                        if k in allowed:
                            t[k] = v
                    self._write(data)
                    return t
        raise KeyError(task_id)

    def delete(self, task_id: int) -> None:
        with self._lock:
            data = self._read()
            before = len(data["tasks"])
            data["tasks"] = [t for t in data["tasks"] if t["id"] != task_id]
            if len(data["tasks"]) == before:
                raise KeyError(task_id)
            self._write(data)
