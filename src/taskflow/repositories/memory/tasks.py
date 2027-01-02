"""In-memory storage for tasks. Used by the fast tests. Same idea as memory/projects.py."""

from datetime import UTC, datetime

from taskflow.domain import Task, TaskStatus


class InMemoryTaskRepository:
    def __init__(self) -> None:
        # id -> Task; empty until the first add()
        self._tasks: dict[int, Task] = {}
        # the id the next add() will hand out
        self._next_id: int = 1

    def add(
        self, project_id: int, title: str, status: TaskStatus = TaskStatus.TODO
    ) -> Task:
        task = Task(
            id=self._next_id,
            project_id=project_id,
            title=title,
            status=status,  # todo unless the caller chose another status
            created_at=datetime.now(UTC),
        )
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get(self, task_id: int) -> Task | None:
        return self._tasks.get(task_id)  # dict.get gives None for a missing key

    def list_all(self, status: TaskStatus | None = None) -> list[Task]:
        # The filter. status=None means "no filter": return every task.
        tasks = list(self._tasks.values())
        if status is None:
            return tasks
        return [task for task in tasks if task.status == status]
