"""In-memory fake for task activity. Used by the fast tests. Same methods as the Mongo one."""

from datetime import UTC, datetime

from taskflow.domain import Activity


class InMemoryActivityRepository:
    def __init__(self) -> None:
        self._entries: list[Activity] = []  # kept in insert order = oldest first
        self._next_id: int = 1

    def add(self, task_id: int, action: str) -> Activity:
        entry = Activity(
            id=str(self._next_id),
            task_id=task_id,
            action=action,
            created_at=datetime.now(UTC),
        )
        self._entries.append(entry)
        self._next_id += 1
        return entry

    def list_for_task(self, task_id: int) -> list[Activity]:
        return [entry for entry in self._entries if entry.task_id == task_id]
