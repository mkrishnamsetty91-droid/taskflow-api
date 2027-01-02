"""Repository tests for comments. Each test runs twice: [memory] fake and [mongo]."""

from datetime import UTC
from typing import Any

import pytest
from pymongo.database import Database

from taskflow.repositories.base import CommentRepository
from taskflow.repositories.memory.comments import InMemoryCommentRepository
from taskflow.repositories.mongo.comments import MongoCommentRepository


@pytest.fixture(params=["memory", "mongo"], ids=["memory", "mongo"])
def comments(request: pytest.FixtureRequest) -> CommentRepository:
    """A fresh, empty comment repository: the in-memory fake or real MongoDB."""
    if request.param == "memory":
        return InMemoryCommentRepository()
    database: Database[dict[str, Any]] = request.getfixturevalue("mongo_database")
    return MongoCommentRepository(database)


def test_add_returns_comment_with_text_id(comments: CommentRepository) -> None:
    comment = comments.add(task_id=1, author_id=2, text="Looks good")

    assert isinstance(comment.id, str)
    assert comment.id != ""
    assert comment.task_id == 1
    assert comment.author_id == 2
    assert comment.text == "Looks good"
    assert comment.created_at.tzinfo == UTC


def test_list_for_task_returns_only_that_task_oldest_first(
    comments: CommentRepository,
) -> None:
    first = comments.add(task_id=1, author_id=1, text="first")
    comments.add(task_id=2, author_id=1, text="other task")
    second = comments.add(task_id=1, author_id=2, text="second")

    result = comments.list_for_task(1)

    # the whole objects match, so every field survived the round trip
    assert result == [first, second]


def test_list_for_task_returns_empty_list_for_task_without_comments(
    comments: CommentRepository,
) -> None:
    comments.add(task_id=1, author_id=1, text="only on task 1")

    assert comments.list_for_task(99) == []
