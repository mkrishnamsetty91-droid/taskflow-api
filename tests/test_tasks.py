"""API tests for the /tasks endpoints. Each test runs twice: [memory] and [mysql]."""

from fastapi.testclient import TestClient


def create_project(client: TestClient) -> int:
    """Helper: create an owner and a project, return the project id."""
    owner = client.post("/users", json={"name": "Owner", "email": "owner@example.com"})
    assert owner.status_code == 201
    project = client.post(
        "/projects", json={"name": "Website", "owner_id": owner.json()["id"]}
    )
    assert project.status_code == 201
    project_id: int = project.json()["id"]
    return project_id


# Worked example: follow this pattern for the other 5 tests.
def test_create_task_returns_201_with_status_todo(client: TestClient) -> None:
    # Arrange
    project_id = create_project(client)

    # Act: no status sent
    response = client.post("/tasks", json={"project_id": project_id, "title": "Design"})

    # Assert: a new task starts as todo
    assert response.status_code == 201
    body = response.json()
    assert isinstance(body["id"], int)
    assert body["title"] == "Design"
    assert body["status"] == "todo"


def test_create_task_returns_404_for_unknown_project(client: TestClient) -> None:
    # Act: no project was created, so project 9999 does not exist
    response = client.post("/tasks", json={"project_id": 9999, "title": "Ghost"})

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Project 9999 not found"}


def test_create_task_returns_422_for_empty_title(client: TestClient) -> None:
    # Arrange: a real project, so only the title is wrong
    project_id = create_project(client)

    # Act
    response = client.post("/tasks", json={"project_id": project_id, "title": ""})

    # Assert
    assert response.status_code == 422


def test_list_tasks_filters_by_status(client: TestClient) -> None:
    # Arrange: one todo task (A) and one done task (B)
    project_id = create_project(client)
    client.post("/tasks", json={"project_id": project_id, "title": "A"})
    client.post(
        "/tasks", json={"project_id": project_id, "title": "B", "status": "done"}
    )

    # Act
    response = client.get("/tasks?status=done")

    # Assert: only B comes back
    assert response.status_code == 200
    titles = [task["title"] for task in response.json()]
    assert titles == ["B"]


def test_list_tasks_without_filter_returns_all(client: TestClient) -> None:
    # Arrange: the same two tasks
    project_id = create_project(client)
    client.post("/tasks", json={"project_id": project_id, "title": "A"})
    client.post(
        "/tasks", json={"project_id": project_id, "title": "B", "status": "done"}
    )

    # Act
    response = client.get("/tasks")

    # Assert: both, oldest first
    assert response.status_code == 200
    titles = [task["title"] for task in response.json()]
    assert titles == ["A", "B"]


def test_list_tasks_returns_422_for_unknown_status(client: TestClient) -> None:
    # Act
    response = client.get("/tasks?status=banana")

    # Assert: FastAPI's error points at the status in the query string
    assert response.status_code == 422
    error = response.json()["detail"][0]
    assert error["loc"] == ["query", "status"]
