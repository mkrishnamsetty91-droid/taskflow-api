"""MySQL storage for users, through a SQLAlchemy Session. Same methods as InMemoryUserRepository."""

from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from taskflow.db.models import UserModel
from taskflow.domain import User


def _to_domain(model: UserModel) -> User:
    """Convert the ORM row into the domain dataclass, so services never see SQLAlchemy."""
    return User(
        id=model.id,
        email=model.email,
        name=model.name,
        # MySQL DATETIME has no time zone; we always store UTC, so we label it UTC on the way out
        created_at=model.created_at.replace(tzinfo=UTC),
    )


class SqlUserRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    # Worked example: look up by primary key, convert, or return None
    def get(self, user_id: int) -> User | None:
        # SELECT ... WHERE id = %s; None if there is no row
        model = self.session.get(UserModel, user_id)
        if model is None:
            return None
        return _to_domain(model)

    def add(self, name: str, email: str) -> User:
        # created_at is set in Python: MySQL NOW() is the server's local time, not UTC
        model = UserModel(name=name, email=email, created_at=datetime.now(UTC))
        self.session.add(model)  # staged in the session, nothing sent yet
        self.session.commit()  # INSERT + COMMIT; MySQL's AUTO_INCREMENT fills model.id
        return _to_domain(model)

    def get_by_email(self, email: str) -> User | None:
        # SELECT ... WHERE email = %s  (email is sent as a parameter, never pasted into SQL)
        model = self.session.scalar(select(UserModel).where(UserModel.email == email))
        if model is None:
            return None
        return _to_domain(model)

    def list_all(self) -> list[User]:
        models = self.session.scalars(select(UserModel).order_by(UserModel.id))
        return [_to_domain(model) for model in models]
