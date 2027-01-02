"""In-memory storage for projects. Used by the fast tests. Same idea as memory/users.py."""

from datetime import UTC, datetime

from taskflow.domain import Project


class InMemoryProjectRepository:
    def __init__(self) -> None:
        # id -> Project; empty until the first add()
        self._projects: dict[int, Project] = {}
        # the id the next add() will hand out
        self._next_id: int = 1

    def add(self, name: str, owner_id: int) -> Project:
        project = Project(
            id=self._next_id,
            name=name,
            owner_id=owner_id,
            created_at=datetime.now(UTC),
        )
        self._projects[self._next_id] = project
        self._next_id += 1
        return project

    def get(self, project_id: int) -> Project | None:
        # dict.get returns None when the id is not there
        return self._projects.get(project_id)
