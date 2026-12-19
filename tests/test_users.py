"""API tests for the /users endpoint."""

from fastapi.testclient import TestClient

from taskflow.main import app

client = TestClient(app)


def test_list_users_returns_empty_list() -> None:
    response = client.get("/users")
    assert response.status_code == 200
    assert response.json() == []