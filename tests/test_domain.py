import json
from dataclasses import FrozenInstanceError
from datetime import UTC, datetime
from typing import Any

import pytest

from taskflow.domain import Comment, Project, Task, TaskStatus, User


def test_create_comment() -> None:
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


def make_task(**overrides: Any) -> Task:
    fields: dict[str, Any] = {
        "id": 1,
        "project_id": 1,
        "title": "Write tests",
        "status": TaskStatus.TODO,
        "created_at": datetime(2026, 1, 1, tzinfo=UTC),
    }
    fields.update(overrides)
    return Task(**fields)


@pytest.mark.parametrize(
      ("member", "expected"),
      [
          (TaskStatus.TODO, "todo"),
          (TaskStatus.IN_PROGRESS, "in_progress"),
          (TaskStatus.DONE, "done"),
      ],
      )
def  test_task_status_member_equals_plain_string(
      member: TaskStatus, expected: str
  ) -> None:
      assert member == expected


# Test 2: Enum member equals plain string
@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("todo",TaskStatus.TODO,),
        ("in_progress",TaskStatus.IN_PROGRESS,),
        ("done",TaskStatus.DONE, ),
    ],
)

def test_task_status_can_be_created_from_string(
    value: str, expected: TaskStatus
) -> None:
    assert TaskStatus(value) is expected

# Test 3: Enum rejects unknown values
def test_task_status_rejects_unknown_value() -> None:
    with pytest.raises(ValueError):
        TaskStatus("archived")


# Test 4: Enum serializes to JSON string
def test_task_status_serializes_to_json_string() -> None:
    assert json.dumps(TaskStatus.TODO) == '"todo"'