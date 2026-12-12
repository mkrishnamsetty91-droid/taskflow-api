from dataclasses import FrozenInstanceError
from datetime import UTC, datetime

import pytest

from taskflow.domain import Comment, Project, Task, TaskStatus, User


def test_Comment() -> None:
    comment = Comment(
        id= 1,
        task_id=1,
        author_id= 1,
        text= "should be revised",
        created_at= datetime.now(UTC)
    )
    assert comment.id == 1
    assert comment.task_id == 1


def test_user_is_frozen() -> None:
    user = User(
        id=1,
        email="test@example.com",
        name="John",
        created_at=datetime.now(UTC)
    )

    with pytest.raises(FrozenInstanceError):
        # Assigning to a frozen field is the point of this test, so mypy's read-only error is expected.
        user.name = "David"  # type: ignore[misc]


def test_project() -> None:
    project = Project(
        id= 1,
        name="Claude API",
        owner_id= 1,
        created_at= datetime.now(UTC)
    )

    assert project.id == 1
    assert project.name == "Claude API"


def test_create_task() -> None:
    task = Task(
        id=101,
        project_id=1,
        title="Test API",
        status=TaskStatus.TODO,
        created_at=datetime.now(UTC)
    )

    assert task.status == TaskStatus.TODO
    assert task.assignee_id is None


def test_create_user() -> None:
    user = User(
        id=1,
        email="test@example.com",
        name="John",
        created_at=datetime.now(UTC)
    )

    assert user.id == 1
    assert user.name == "John"