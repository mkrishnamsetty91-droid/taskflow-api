from datetime import datetime

from pydantic import BaseModel, Field

from taskflow.domain import TaskStatus


class TaskCreate(BaseModel):
    """What the client sends to create a task. status is optional: "todo" if not sent."""

    project_id: int
    title: str = Field(min_length=1, max_length=100)
    status: TaskStatus = TaskStatus.TODO


class TaskRead(BaseModel):
    """What the client gets back."""

    id: int
    project_id: int
    title: str
    status: TaskStatus
    assignee_id: int | None
    created_at: datetime
