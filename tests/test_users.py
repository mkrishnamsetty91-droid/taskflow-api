"""API tests for the /users endpoint."""

from fastapi.testclient import TestClient

from taskflow.main import app

client = TestClient(app)

# All tests share one in-memory service (module level in api/users.py), so users
# stay stored between tests. Until Day 9 gives each test a fresh repository:
# every test uses its own email, and nothing assumes a fixed id.


def test_list_users_returns_empty_list() -> None:
    # Order-dependent until Day 9: passes only because it runs before any POST.
    response = client.get("/users")

    assert response.status_code == 200
    assert response.json() == []


def test_create_user_returns_201_with_id() -> None:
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


def test_create_user_returns_409_for_duplicate_email() -> None:
    # Arrange: the first create succeeds
    payload = {"name": "Dup", "email": "dup@example.com"}
    first = client.post("/users", json=payload)
    assert first.status_code == 201

    # Act: the same email again
    response = client.post("/users", json=payload)

    # Assert
    assert response.status_code == 409
    assert "detail" in response.json()


def test_get_user_returns_200_for_existing_user() -> None:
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


def test_get_user_returns_404_for_unknown_id() -> None:
    response = client.get("/users/9999")

    assert response.status_code == 404
    assert response.json() == {"detail": "User 9999 not found"}


def test_create_user_returns_422_for_bad_email() -> None:
    response = client.post("/users", json={"name": "Ana", "email": "not-an-email"})

    assert response.status_code == 422
