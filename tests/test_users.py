"""API tests for the /users endpoint."""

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


def test_create_user_returns_422_for_bad_email(client: TestClient) -> None:
    response = client.post("/users", json={"name": "Ana", "email": "not-an-email"})

    assert response.status_code == 422


# Deliberately last: it runs after tests that create users and still sees an
# empty list, which proves each test gets a fresh repository.
def test_list_users_returns_empty_list(client: TestClient) -> None:
    response = client.get("/users")

    assert response.status_code == 200
    assert response.json() == []
