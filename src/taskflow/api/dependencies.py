"""Providers that FastAPI calls to build what each endpoint needs."""

from typing import Annotated

from fastapi import Depends

from taskflow.repositories.memory.users import InMemoryUserRepository
from taskflow.services.users import UserService

# The running app keeps ONE repository, so data survives between requests.
# Tests replace get_user_repository to get a fresh one per test.
_repository = InMemoryUserRepository()


def get_user_repository() -> InMemoryUserRepository:
    return _repository


def get_user_service(
    repository: Annotated[InMemoryUserRepository, Depends(get_user_repository)],
) -> UserService:
    return UserService(repository)
