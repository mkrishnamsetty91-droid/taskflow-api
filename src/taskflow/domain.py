from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum


class TaskStatus(StrEnum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"


@dataclass(frozen=True)
class User:
    id: int
    email: str
    name: str
    created_at: datetime


@dataclass(frozen=True)
class Project:
    id: int
    name: str
    owner_id: int
    created_at: datetime


@dataclass(frozen=True)
class Task:
    id: int
    project_id: int
    title: str
    status: TaskStatus
    created_at: datetime
    assignee_id: int | None = None


@dataclass(frozen=True)
class Comment:
    id: int
    task_id: int
    author_id: int
    text: str
    created_at: datetime

