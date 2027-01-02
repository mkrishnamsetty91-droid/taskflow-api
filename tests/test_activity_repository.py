"""Repository tests for task activity. Each test runs twice: [memory] fake and [mongo]."""

from datetime import UTC
from typing import Any

import pytest
from pymongo.database import Database

from taskflow.repositories.base import ActivityRepository
from taskflow.repositories.memory.activity import InMemoryActivityRepository
from taskflow.repositories.mongo.activity import MongoActivityRepository


@pytest.fixture(params=["memory", "mongo"], ids=["memory", "mongo"])
def activity(request: pytest.FixtureRequest) -> ActivityRepository:
    """A fresh, empty activity repository: the in-memory fake or real MongoDB."""
    if request.param == "memory":
        return InMemoryActivityRepository()
    database: Database[dict[str, Any]] = request.getfixturevalue("mongo_database")
    return MongoActivityRepository(database)


def test_add_returns_entry_with_text_id(activity: ActivityRepository) -> None:
    entry = activity.add(task_id=5, action="task_created")

    assert isinstance(entry.id, str)
    assert entry.task_id == 5
    assert entry.action == "task_created"
    assert entry.created_at.tzinfo == UTC


def test_list_for_task_returns_history_oldest_first(
    activity: ActivityRepository,
) -> None:
    created = activity.add(task_id=5, action="task_created")
    activity.add(task_id=6, action="task_created")
    commented = activity.add(task_id=5, action="comment_added")

    assert activity.list_for_task(5) == [created, commented]


def test_list_for_task_returns_empty_list_for_unknown_task(
    activity: ActivityRepository,
) -> None:
    assert activity.list_for_task(99) == []
