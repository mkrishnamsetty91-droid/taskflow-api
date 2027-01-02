"""API tests for a task's comments and activity. Each test runs twice: [memory] and [mysql].

In the [mysql] run, tasks and users are in MySQL and comments and activity are in MongoDB.
"""

import pytest
from fastapi.testclient import TestClient


def create_task(client: TestClient) -> tuple[int, int]:
    """Helper: create a user, a project and a task. Return (task_id, user_id)."""
    user = client.post("/users", json={"name": "Asha", "email": "asha@example.com"})
    assert user.status_code == 201
    user_id: int = user.json()["id"]
    project = client.post("/projects", json={"name": "Website", "owner_id": user_id})
    assert project.status_code == 201
    task = client.post(
        "/tasks", json={"project_id": project.json()["id"], "title": "Design"}
    )
    assert task.status_code == 201
    task_id: int = task.json()["id"]
    return task_id, user_id


def test_add_comment_returns_201_with_text_id(client: TestClient) -> None:
    task_id, user_id = create_task(client)

    response = client.post(
        f"/tasks/{task_id}/comments", json={"author_id": user_id, "text": "Looks good"}
    )

    assert response.status_code == 201
    body = response.json()
    assert isinstance(body["id"], str)
    assert body["task_id"] == task_id
    assert body["author_id"] == user_id
    assert body["text"] == "Looks good"


def test_add_comment_returns_404_for_unknown_task(client: TestClient) -> None:
    response = client.post("/tasks/9999/comments", json={"author_id": 1, "text": "Hi"})

    assert response.status_code == 404
    assert response.json() == {"detail": "Task 9999 not found"}


def test_add_comment_returns_404_for_unknown_author(client: TestClient) -> None:
    task_id, _ = create_task(client)

    response = client.post(
        f"/tasks/{task_id}/comments", json={"author_id": 9999, "text": "Hi"}
    )

    assert response.status_code == 404
    assert response.json() == {"detail": "User 9999 not found"}


@pytest.mark.parametrize(
    "payload",
    [{"author_id": 1, "text": ""}, {"author_id": 1}, {"text": "no author"}],
    ids=["empty-text", "missing-text", "missing-author"],
)
def test_add_comment_returns_422_for_invalid_body(
    client: TestClient, payload: dict[str, object]
) -> None:
    task_id, _ = create_task(client)

    response = client.post(f"/tasks/{task_id}/comments", json=payload)

    assert response.status_code == 422


def test_list_comments_returns_only_that_task_oldest_first(client: TestClient) -> None:
    task_id, user_id = create_task(client)
    # a second task in the same project (MySQL ids differ between runs, so read it back)
    project_id = client.get("/tasks").json()[0]["project_id"]
    other = client.post("/tasks", json={"project_id": project_id, "title": "Other"})
    other_id = other.json()["id"]
    for text in ["first", "second"]:
        client.post(
            f"/tasks/{task_id}/comments", json={"author_id": user_id, "text": text}
        )
    client.post(f"/tasks/{other_id}/comments", json={"author_id": user_id, "text": "x"})

    response = client.get(f"/tasks/{task_id}/comments")

    assert response.status_code == 200
    assert [c["text"] for c in response.json()] == ["first", "second"]


def test_list_comments_returns_404_for_unknown_task(client: TestClient) -> None:
    response = client.get("/tasks/9999/comments")

    assert response.status_code == 404
    assert response.json() == {"detail": "Task 9999 not found"}


def test_activity_records_task_created_then_comment_added(client: TestClient) -> None:
    task_id, user_id = create_task(client)
    client.post(f"/tasks/{task_id}/comments", json={"author_id": user_id, "text": "Hi"})

    response = client.get(f"/tasks/{task_id}/activity")

    assert response.status_code == 200
    assert [a["action"] for a in response.json()] == ["task_created", "comment_added"]


def test_activity_returns_404_for_unknown_task(client: TestClient) -> None:
    response = client.get("/tasks/9999/activity")

    assert response.status_code == 404
    assert response.json() == {"detail": "Task 9999 not found"}
