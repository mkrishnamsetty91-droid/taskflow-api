"""HTTP endpoints for a task's comments and activity. Turns service exceptions into status codes."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from taskflow.api.dependencies import get_comment_service
from taskflow.schemas.comments import ActivityRead, CommentCreate, CommentRead
from taskflow.services.comments import CommentService
from taskflow.services.tasks import TaskNotFound
from taskflow.services.users import UserNotFound

router = APIRouter(prefix="/tasks/{task_id}", tags=["comments"])


def _task_not_found(task_id: int) -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail=f"Task {task_id} not found"
    )


@router.post("/comments", status_code=status.HTTP_201_CREATED)
def add_comment(
    task_id: int,
    payload: CommentCreate,
    service: Annotated[CommentService, Depends(get_comment_service)],
) -> CommentRead:
    try:
        comment = service.add_comment(task_id, payload.author_id, payload.text)
    except TaskNotFound:
        raise _task_not_found(task_id) from None
    except UserNotFound:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User {payload.author_id} not found",
        ) from None
    return CommentRead.model_validate(comment, from_attributes=True)


@router.get("/comments")
def list_comments(
    task_id: int,
    service: Annotated[CommentService, Depends(get_comment_service)],
) -> list[CommentRead]:
    try:
        comments = service.list_comments(task_id)
    except TaskNotFound:
        raise _task_not_found(task_id) from None
    return [CommentRead.model_validate(c, from_attributes=True) for c in comments]


@router.get("/activity")
def list_activity(
    task_id: int,
    service: Annotated[CommentService, Depends(get_comment_service)],
) -> list[ActivityRead]:
    try:
        entries = service.list_activity(task_id)
    except TaskNotFound:
        raise _task_not_found(task_id) from None
    return [ActivityRead.model_validate(e, from_attributes=True) for e in entries]
