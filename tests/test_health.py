"""API tests for the /health endpoints."""

from collections.abc import Iterator
from typing import Any

import pytest
from fastapi.testclient import TestClient
from pymongo import MongoClient
from pymongo.database import Database
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from taskflow.api.dependencies import get_mongo_database, get_session
from taskflow.db.mongo import settings
from taskflow.main import app

client = TestClient(app)

# Nothing listens on port 1, so connections there fail straight away.
NO_SERVER_MONGO = "mongodb://127.0.0.1:1"
NO_SERVER_MYSQL = "mysql+pymysql://nobody:nothing@127.0.0.1:1/none"


@pytest.fixture(autouse=True)
def reset_overrides() -> Iterator[None]:
    yield
    app.dependency_overrides.clear()


def test_health_returns_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_ready_returns_200_when_both_databases_are_up() -> None:
    response = client.get("/health/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "mysql": "ok", "mongo": "ok"}


def test_ready_returns_503_when_mongo_is_down() -> None:
    down: MongoClient[dict[str, Any]] = MongoClient(
        NO_SERVER_MONGO, serverSelectionTimeoutMS=200
    )
    app.dependency_overrides[get_mongo_database] = lambda: down["taskflow"]

    response = client.get("/health/ready")
    down.close()

    assert response.status_code == 503
    assert response.json() == {"status": "down", "mysql": "ok", "mongo": "down"}


def test_ready_returns_503_when_mysql_is_down() -> None:
    engine = create_engine(NO_SERVER_MYSQL, connect_args={"connect_timeout": 1})

    def broken_session() -> Iterator[Session]:
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = broken_session

    response = client.get("/health/ready")
    engine.dispose()

    assert response.status_code == 503
    assert response.json() == {"status": "down", "mysql": "down", "mongo": "ok"}


def test_mongo_database_name_comes_from_settings() -> None:
    database: Database[dict[str, Any]] = get_mongo_database()

    assert database.name == settings.mongo_db
