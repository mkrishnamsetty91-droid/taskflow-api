"""Shared pytest fixtures."""

from collections.abc import Iterator
from typing import Any

import pytest
from fastapi.testclient import TestClient
from pymongo import MongoClient
from pymongo.database import Database
from sqlalchemy.orm import Session

from taskflow.api.dependencies import (
    get_project_repository,
    get_task_repository,
    get_user_repository,
)
from taskflow.config import Settings
from taskflow.db.session import engine
from taskflow.main import app
from taskflow.repositories.base import ProjectRepository, TaskRepository, UserRepository
from taskflow.repositories.memory.projects import InMemoryProjectRepository
from taskflow.repositories.memory.tasks import InMemoryTaskRepository
from taskflow.repositories.memory.users import InMemoryUserRepository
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
    client: MongoClient[dict[str, Any]] = MongoClient(
        Settings().mongo_url, tz_aware=True, serverSelectionTimeoutMS=3000
    )
    client.drop_database(MONGO_TEST_DB)  # start empty even if a run was interrupted
    try:
        yield client[MONGO_TEST_DB]
    finally:
        client.drop_database(MONGO_TEST_DB)
        client.close()


# Every test that uses `client` runs twice: test_x[memory] and test_x[mysql].
@pytest.fixture(params=["memory", "mysql"], ids=["memory", "mysql"])
def client(request: pytest.FixtureRequest) -> Iterator[TestClient]:
    """A TestClient whose app uses fresh, empty repositories (all memory or all MySQL)."""
    users: UserRepository
    projects: ProjectRepository
    tasks: TaskRepository

    if request.param == "memory":
        users = InMemoryUserRepository()
        projects = InMemoryProjectRepository()
        tasks = InMemoryTaskRepository()
    else:
        # asked for only in the mysql run, so memory runs never touch MySQL;
        # all repositories share one session, so all are rolled back together
        session = request.getfixturevalue("mysql_session")
        users = SqlUserRepository(session)
        projects = SqlProjectRepository(session)
        tasks = SqlTaskRepository(session)

    # Swap every repository the app uses, always the same kind (memory or MySQL)
    app.dependency_overrides[get_user_repository] = lambda: users
    app.dependency_overrides[get_project_repository] = lambda: projects
    app.dependency_overrides[get_task_repository] = lambda: tasks

    # The test runs here
    yield TestClient(app)

    # Teardown: put the real dependency back for the next test
    app.dependency_overrides.clear()
