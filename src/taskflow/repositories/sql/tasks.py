"""MySQL storage for tasks, through a SQLAlchemy Session. Same idea as sql/projects.py."""

from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from taskflow.db.models import TaskModel
from taskflow.domain import Task, TaskStatus


def _to_domain(model: TaskModel) -> Task:
    """Convert the ORM row into the domain dataclass, so services never see SQLAlchemy."""
    return Task(
        id=model.id,
        project_id=model.project_id,
        title=model.title,
        status=model.status,
        assignee_id=model.assignee_id,
        # MySQL DATETIME has no time zone; we always store UTC, so we label it UTC
        created_at=model.created_at.replace(tzinfo=UTC),
    )


class SqlTaskRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(
        self, project_id: int, title: str, status: TaskStatus = TaskStatus.TODO
    ) -> Task:
        model = TaskModel(
            project_id=project_id,
            title=title,
            status=status,
            created_at=datetime.now(UTC),
        )
        self.session.add(model)
        self.session.commit()  # INSERT + COMMIT; MySQL fills model.id
        return _to_domain(model)

    def get(self, task_id: int) -> Task | None:
        model = self.session.get(TaskModel, task_id)  # SELECT ... WHERE id = ?
        return _to_domain(model) if model is not None else None

    def list_all(self, status: TaskStatus | None = None) -> list[Task]:
        # The query starts as "every task, oldest first"
        query = select(TaskModel).order_by(TaskModel.id)
        if status is not None:
            query = query.where(TaskModel.status == status)  # WHERE status = 'todo'
        models = self.session.scalars(query)
        return [_to_domain(model) for model in models]
