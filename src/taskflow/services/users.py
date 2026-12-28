"""Business rules for users. Knows nothing about HTTP."""

from taskflow.domain import User
from taskflow.repositories.memory.users import InMemoryUserRepository


class EmailAlreadyExists(Exception):
    """Raised when a user with this email is already stored."""


class UserNotFound(Exception):
    """Raised when no user has the given id."""


class UserService:
    def __init__(self, repository: InMemoryUserRepository) -> None:
        self.repository = repository

    def create_user(self, name: str, email: str) -> User:
        if self.repository.get_by_email(email) is not None:
            raise EmailAlreadyExists(email)
        return self.repository.add(name, email)

    def get_user(self, user_id: int) -> User:
        user = self.repository.get(user_id)
        if user is None:
            raise UserNotFound(user_id)
        return user

    def list_users(self) -> list[User]:
        return self.repository.list_all()