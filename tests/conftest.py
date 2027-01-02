"""Shared pytest fixtures."""

from collections.abc import Iterator
from typing import Any

import pytest
from fastapi.testclient import TestClient
from pymongo.database import Database
from sqlalchemy.orm import Session

from taskflow.api.dependencies import (
    get_activity_repository,
    get_comment_repository,
    get_project_repository,
    get_task_repository,
    get_user_repository,
)
from taskflow.db.mongo import mongo_client
from taskflow.db.session import engine
from taskflow.main import app
from taskflow.repositories.base import (
    ActivityRepository,
    CommentRepository,
    ProjectRepository,
    TaskRepository,
    UserRepository,
)
from taskflow.repositories.memory.activity import InMemoryActivityRepository
from taskflow.repositories.memory.comments import InMemoryCommentRepository
from taskflow.repositories.memory.projects import InMemoryProjectRepository
from taskflow.repositories.memory.tasks import InMemoryTaskRepository
from taskflow.repositories.memory.users import InMemoryUserRepository
from taskflow.repositories.mongo.activity import MongoActivityRepository
from taskflow.repositories.mongo.comments import MongoCommentRepository
from taskflow.repositories.sql.projects import SqlProjectRepository
from taskflow.repositories.sql.tasks import SqlTaskRepository
from taskflow.repositories.sql.users import SqlUserRepository


@pytest.fixture
def mysql_session() -> Iterator[Session]:
    """A Session on real MySQL whose changes are all undone after the test.

    The test runs inside one outer transaction. The repository's commit() only
    releases a savepoint inside it (join_transaction_mode="create_savepoint"),
    so nothing is really saved, and the rollback at the end leaves the tables
    exactly as they were.
    """
    with engine.connect() as connection:
        transaction = connection.begin()
        session = Session(bind=connection, join_transaction_mode="create_savepoint")
        try:
            yield session
        finally:
            session.close()
            transaction.rollback()


# Tests never use the real "taskflow" Mongo database: they get their own, deleted after
# each test, so practice data and other local databases are never touched.
MONGO_TEST_DB = "taskflow_test"


@pytest.fixture
def mongo_database() -> Iterator[Database[dict[str, Any]]]:
    """An empty Mongo database for one test, dropped afterwards."""
    # the app's own client (same MONGO_URL), but a different database name
    mongo_client.drop_database(
        MONGO_TEST_DB
    )  # start empty even if a run was interrupted
    try:
        yield mongo_client[MONGO_TEST_DB]
    finally:
        mongo_client.drop_database(MONGO_TEST_DB)


# Every test that uses `client` runs twice: test_x[memory] and test_x[mysql].
# [mysql] means the real databases: MySQL for users, projects and tasks, and
# MongoDB (the taskflow_test database) for comments and activity.
@pytest.fixture(params=["memory", "mysql"], ids=["memory", "mysql"])
def client(request: pytest.FixtureRequest) -> Iterator[TestClient]:
    """A TestClient whose app uses fresh, empty repositories (all memory or all real)."""
    users: UserRepository
    projects: ProjectRepository
    tasks: TaskRepository
    comments: CommentRepository
    activity: ActivityRepository

    if request.param == "memory":
        users = InMemoryUserRepository()
        projects = InMemoryProjectRepository()
        tasks = InMemoryTaskRepository()
        comments = InMemoryCommentRepository()
        activity = InMemoryActivityRepository()
    else:
        # asked for only in the mysql run, so memory runs never touch MySQL;
        # all repositories share one session, so all are rolled back together
        session = request.getfixturevalue("mysql_session")
        users = SqlUserRepository(session)
        projects = SqlProjectRepository(session)
        tasks = SqlTaskRepository(session)
        database = request.getfixturevalue("mongo_database")  # dropped after the test
        comments = MongoCommentRepository(database)
        activity = MongoActivityRepository(database)

    # Swap every repository the app uses, always the same kind (memory or real)
    app.dependency_overrides[get_user_repository] = lambda: users
    app.dependency_overrides[get_project_repository] = lambda: projects
    app.dependency_overrides[get_task_repository] = lambda: tasks
    app.dependency_overrides[get_comment_repository] = lambda: comments
    app.dependency_overrides[get_activity_repository] = lambda: activity

    # The test runs here
    yield TestClient(app)

    # Teardown: put the real dependency back for the next test
    app.dependency_overrides.clear()
