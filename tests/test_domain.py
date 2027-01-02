import dataclasses
import json
from dataclasses import FrozenInstanceError
from datetime import UTC, datetime
from typing import Any

import pytest

from taskflow.domain import Comment, Project, Task, TaskStatus, User


def test_create_comment() -> None:
    comment = Comment(
        id= "1",
        task_id=1,
        author_id= 1,
        text= "should be revised",
        created_at= datetime.now(UTC)
    )
    assert comment.id == "1"
    assert comment.task_id == 1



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


@pytest.mark.parametrize(
    ("entity", "field"),
    [
        (
            User(
                id=1,
                email="john@example.com",
                name="John",
                created_at=datetime(2026, 1, 1, tzinfo=UTC),
            ),
            "name",
        ),
        (
            Project(
                id=1,
                name="My Project",
                owner_id=1,
                created_at=datetime(2026, 1, 1, tzinfo=UTC),
            ),
            "name",
        ),
        (
            make_task(),
            "title",
        ),
        (
            Comment(
                id="1",
                task_id=1,
                author_id=1,
                text="My first comment",
                created_at=datetime(2026, 1, 1, tzinfo=UTC),
            ),
            "text",
        ),
    ],
    ids=["user", "project", "task", "comment"],
)
def test_entity_is_frozen(entity: object, field: str) -> None:
    with pytest.raises(FrozenInstanceError):
        setattr(entity, field, "new value")


def test_replace_returns_new_task_and_keeps_original() -> None:
    original = make_task()

    updated = dataclasses.replace(
        original,
        status=TaskStatus.DONE
    )

    assert updated.status is TaskStatus.DONE
    assert original.status is TaskStatus.TODO
    assert updated is not original


def test_tasks_with_same_fields_are_equal() -> None:
    first = make_task()
    second = make_task()

    assert first == second
    assert first is not second


def test_tasks_with_different_ids_are_not_equal() -> None:
    first = make_task()
    second = make_task(id=2)

    assert first != second


def test_equal_tasks_collapse_to_one_in_a_set() -> None:
    first = make_task()
    second = make_task()

    tasks = {first, second}
    assert len(tasks) == 1
    assert first in tasks


def test_tasks_cannot_be_ordered() -> None:
    first = make_task()
    second = make_task(id=2)

    with pytest.raises(TypeError):
        _ = first < second  # type: ignore[operator]  # Task has no ordering; the TypeError is the point



def test_task_assignee_defaults_to_none() -> None:
    task = make_task()
    assert task.assignee_id is None


def test_task_keeps_given_assignee_id() -> None:
    task = make_task(assignee_id=7)
    assert task.assignee_id == 7


def test_missing_required_field_raises_type_error() -> None:
    with pytest.raises(TypeError, match="title"):
        Task(
            # type: ignore[call-arg]  # title is left out on purpose
            id=1,
            project_id=1,
            status=TaskStatus.TODO,
            created_at=datetime(2026, 1, 1, tzinfo=UTC)
        )





