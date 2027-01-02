"""API tests for the /projects endpoints. Each test runs twice: [memory] and [mysql]."""

from fastapi.testclient import TestClient


def create_owner(client: TestClient) -> int:
    """Helper: create a user to own projects and return their id."""
    response = client.post(
        "/users", json={"name": "Owner", "email": "owner@example.com"}
    )
    assert response.status_code == 201
    user_id: int = response.json()["id"]
    return user_id


# Worked example: follow this pattern for the other 5 tests.
def test_create_project_returns_201_for_existing_owner(client: TestClient) -> None:
    # Arrange
    owner_id = create_owner(client)

    # Act
    response = client.post("/projects", json={"name": "Website", "owner_id": owner_id})

    # Assert
    assert response.status_code == 201
    body = response.json()
    assert isinstance(body["id"], int)
    assert body["name"] == "Website"
    assert body["owner_id"] == owner_id


def test_create_project_returns_404_for_unknown_owner(client: TestClient) -> None:
    # Act: no user was created, so owner 9999 does not exist
    response = client.post("/projects", json={"name": "Ghost", "owner_id": 9999})

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "User 9999 not found"}


def test_get_project_returns_200_for_existing_project(client: TestClient) -> None:
    # Arrange: create an owner and a project, remember the id the server gave it
    owner_id = create_owner(client)
    created = client.post("/projects", json={"name": "Website", "owner_id": owner_id})
    project_id = created.json()["id"]

    # Act
    response = client.get(f"/projects/{project_id}")

    # Assert
    assert response.status_code == 200
    body = response.json()
    assert body["id"] == project_id
    assert body["name"] == "Website"


def test_get_project_returns_404_for_unknown_id(client: TestClient) -> None:
    # Act
    response = client.get("/projects/9999")

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Project 9999 not found"}


def test_create_project_returns_422_for_empty_name(client: TestClient) -> None:
    # Arrange: a real owner, so only the name is wrong
    owner_id = create_owner(client)

    # Act
    response = client.post("/projects", json={"name": "", "owner_id": owner_id})

    # Assert
    assert response.status_code == 422


def test_get_project_returns_422_for_non_integer_id(client: TestClient) -> None:
    # Act
    response = client.get("/projects/abc")

    # Assert: FastAPI's error points at the project_id in the path
    assert response.status_code == 422
    error = response.json()["detail"][0]
    assert error["loc"] == ["path", "project_id"]
