"""Providers that FastAPI calls to build what each endpoint needs.

Per request: get_session -> get_user_repository -> get_user_service -> endpoint.
Tests replace get_user_repository with an in-memory one (see tests/conftest.py).
"""

from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from taskflow.db.session import SessionLocal
from taskflow.repositories.base import UserRepository
from taskflow.repositories.sql.users import SqlUserRepository
from taskflow.services.users import UserService


def get_session() -> Iterator[Session]:
    """One Session per request, closed when the response is done."""
    with SessionLocal() as session:  # opens the session; closes it when the block ends
        yield session  # FastAPI runs the request here, then comes back to close


def get_user_repository(
    session: Annotated[Session, Depends(get_session)],
) -> UserRepository:
    return SqlUserRepository(session)


# The parameter type is the interface (UserRepository), not a concrete class,
# so the service works the same whether the repository is SQL or in-memory.
def get_user_service(
    repository: Annotated[UserRepository, Depends(get_user_repository)],
) -> UserService:
    return UserService(repository)
