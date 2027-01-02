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
    id: str  # MongoDB ObjectId as text, e.g. "6b38719f517c673a7923a7a6"
    task_id: int
    author_id: int
    text: str
    created_at: datetime


@dataclass(frozen=True)
class Activity:
    """One entry in a task's history, e.g. "task_created" or "comment_added"."""

    id: str  # MongoDB ObjectId as text
    task_id: int
    action: str
    created_at: datetime
