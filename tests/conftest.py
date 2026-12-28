"""Shared pytest fixtures."""

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from taskflow.api.dependencies import get_user_repository
from taskflow.main import app
from taskflow.repositories.memory.users import InMemoryUserRepository


@pytest.fixture
def client() -> Iterator[TestClient]:
    """A TestClient whose app uses a fresh, empty user repository."""
    # Setup: a new repository for this test only
    repository = InMemoryUserRepository()
    app.dependency_overrides[get_user_repository] = lambda: repository

    # The test runs here
    yield TestClient(app)

    # Teardown: put the real dependency back for the next test
    app.dependency_overrides.clear()
