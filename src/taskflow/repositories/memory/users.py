"""In-memory storage for users. Used by tests and until MySQL arrives in Week 3."""

from datetime import UTC, datetime

from taskflow.domain import User


class InMemoryUserRepository:
    def __init__(self) -> None:
        # id -> User; empty until the first add()
        self._users: dict[int, User] = {}
        # the id the next add() will hand out
        self._next_id: int = 1

    def add(self, name: str, email: str) -> User:
        user = User(
            id=self._next_id,
            name=name,
            email=email,
            created_at=datetime.now(UTC),

        )
        self._users[self._next_id] = user
        self._next_id += 1
        return user


    def get(self, user_id: int) -> User | None:
        return self._users.get(user_id)


    def get_by_email(self, email: str) -> User | None:
        # Case-insensitive, like MySQL's utf8mb4_0900_ai_ci collation on users.email
        for user in self._users.values():
            if user.email.lower() == email.lower():
                return user
        return None

    def list_all(self) -> list[User]:
        return list(self._users.values())

