"""Repository interfaces: what the services need from storage, not how it is stored.

Any class with these methods (same names, parameters and return types) counts as a
UserRepository. It does not have to inherit from it: mypy checks the shape.
InMemoryUserRepository (memory/) and SqlUserRepository (sql/, Day 13) both fit.
"""

from typing import Protocol

from taskflow.domain import User


class UserRepository(Protocol):
    # Signatures only. The body is "..." because a Protocol describes a method,
    # it does not implement it.
    def add(self, name: str, email: str) -> User: ...

    def get(self, user_id: int) -> User | None: ...  # None: no user with this id

    def get_by_email(self, email: str) -> User | None: ...  # None: email not used yet

    def list_all(self) -> list[User]: ...
