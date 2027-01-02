"""MySQL storage for projects, through a SQLAlchemy Session. Same idea as sql/users.py."""

from datetime import UTC, datetime

from sqlalchemy.orm import Session

from taskflow.db.models import ProjectModel
from taskflow.domain import Project


def _to_domain(model: ProjectModel) -> Project:
    """Convert the ORM row into the domain dataclass, so services never see SQLAlchemy."""
    return Project(
        id=model.id,
        name=model.name,
        owner_id=model.owner_id,
        # MySQL DATETIME has no time zone; we always store UTC, so we label it UTC
        created_at=model.created_at.replace(tzinfo=UTC),
    )


class SqlProjectRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, name: str, owner_id: int) -> Project:
        model = ProjectModel(name=name, owner_id=owner_id, created_at=datetime.now(UTC))
        self.session.add(model)
        self.session.commit()  # INSERT + COMMIT; MySQL fills model.id
        return _to_domain(model)

    def get(self, project_id: int) -> Project | None:
        model = self.session.get(ProjectModel, project_id)  # None if there is no row
        if model is None:
            return None
        return _to_domain(model)
