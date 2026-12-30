"""API tests for the /users endpoint."""

from typing import Any

import pytest
from fastapi.testclient import TestClient

# Each test gets its own `client` (tests/conftest.py) backed by a fresh, empty
# in-memory repository, so tests never see each other's users.


def test_create_user_returns_201_with_id(client: TestClient) -> None:
    # Arrange
    payload = {"name": "Ana", "email": "ana@example.com"}

    # Act
    response = client.post("/users", json=payload)

    # Assert
    assert response.status_code == 201
    body = response.json()
    assert isinstance(body["id"], int)
    assert body["name"] == "Ana"
    assert body["email"] == "ana@example.com"


def test_create_user_returns_409_for_duplicate_email(client: TestClient) -> None:
    # Arrange: the first create succeeds
    payload = {"name": "Dup", "email": "dup@example.com"}
    first = client.post("/users", json=payload)
    assert first.status_code == 201

    # Act: the same email again
    response = client.post("/users", json=payload)

    # Assert
    assert response.status_code == 409
    assert "detail" in response.json()


def test_create_user_returns_409_for_duplicate_email_in_other_case(
    client: TestClient,
) -> None:
    # Arrange: the first create succeeds
    first = client.post("/users", json={"name": "Ana", "email": "ana@example.com"})
    assert first.status_code == 201

    # Act: the same email in upper case
    response = client.post("/users", json={"name": "Ana", "email": "ANA@example.com"})

    # Assert: emails are case-insensitive in both storages
    assert response.status_code == 409


def test_get_user_returns_200_for_existing_user(client: TestClient) -> None:
    # Arrange: create a user and remember the id the server gave it
    created = client.post("/users", json={"name": "Getter", "email": "get@example.com"})
    user_id = created.json()["id"]

    # Act
    response = client.get(f"/users/{user_id}")

    # Assert
    assert response.status_code == 200
    body = response.json()
    assert body["id"] == user_id
    assert body["email"] == "get@example.com"


def test_get_user_returns_404_for_unknown_id(client: TestClient) -> None:
    response = client.get("/users/9999")

    assert response.status_code == 404
    assert response.json() == {"detail": "User 9999 not found"}


def test_get_user_returns_422_for_non_integer_id(client: TestClient) -> None:
    response = client.get("/users/abc")

    # FastAPI rejects it from the `user_id: int` type hint; the body says where.
    assert response.status_code == 422
    error = response.json()["detail"][0]
    assert error["loc"] == ["path", "user_id"]


def test_create_user_returns_422_for_bad_email(client: TestClient) -> None:
    response = client.post("/users", json={"name": "Ana", "email": "not-an-email"})

    assert response.status_code == 422


@pytest.mark.parametrize(
    "data",
    [
        {"email": "ana@example.com"},
        {"name": "Ana"},
        {"name": "Al", "email": "ana@example.com"},
        {"name": "a" * 101, "email": "ana@example.com"},
    ],
    ids=[
        "missing-name",
        "missing-email",
        "name-too-short",
        "name-too-long",
    ],
)
def test_create_user_returns_422_for_invalid_body(
    client: TestClient, data: dict[str, Any]
) -> None:
    response = client.post("/users", json=data)
    assert response.status_code == 422


def test_list_users_returns_created_users(client: TestClient) -> None:
    # Arrange: two users, one POST each
    first = client.post("/users", json={"name": "John", "email": "john@example.com"})
    second = client.post("/users", json={"name": "Emma", "email": "emma@example.com"})
    assert first.status_code == 201
    assert second.status_code == 201

    # Act
    response = client.get("/users")

    # Assert
    assert response.status_code == 200
    body = response.json()
    assert len(body) == 2
    emails = [user["email"] for user in body]
    assert emails == ["john@example.com", "emma@example.com"]


# Deliberately last: it runs after tests that create users and still sees an
# empty list, which proves each test gets a fresh repository.
def test_list_users_returns_empty_list(client: TestClient) -> None:
    response = client.get("/users")

    assert response.status_code == 200
    assert response.json() == []
