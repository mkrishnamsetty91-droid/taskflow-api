"""In-memory fake for comments. Used by the fast tests. Same methods as the Mongo one."""

from datetime import UTC, datetime

from taskflow.domain import Comment


class InMemoryCommentRepository:
    def __init__(self) -> None:
        self._comments: list[Comment] = []  # kept in insert order = oldest first
        self._next_id: int = 1

    def add(self, task_id: int, author_id: int, text: str) -> Comment:
        comment = Comment(
            id=str(self._next_id),  # Mongo gives text ids, so the fake does too
            task_id=task_id,
            author_id=author_id,
            text=text,
            created_at=datetime.now(UTC),
        )
        self._comments.append(comment)
        self._next_id += 1
        return comment

    def list_for_task(self, task_id: int) -> list[Comment]:
        return [comment for comment in self._comments if comment.task_id == task_id]
