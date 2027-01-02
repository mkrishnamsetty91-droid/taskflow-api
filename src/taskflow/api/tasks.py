"""HTTP endpoints for tasks. Turns service exceptions into status codes."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status

from taskflow.api.dependencies import get_task_service
from taskflow.domain import TaskStatus
from taskflow.schemas.tasks import TaskCreate, TaskRead
from taskflow.services.projects import ProjectNotFound
from taskflow.services.tasks import TaskService

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("", status_code=status.HTTP_201_CREATED)
def create_task(
    payload: TaskCreate,
    service: Annotated[TaskService, Depends(get_task_service)],
) -> TaskRead:
    try:
        task = service.create_task(payload.project_id, payload.title, payload.status)
    except ProjectNotFound:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Project {payload.project_id} not found",
        ) from None
    return TaskRead.model_validate(task, from_attributes=True)


@router.get("")
def list_tasks(
    service: Annotated[TaskService, Depends(get_task_service)],
    # ?status=todo is a query parameter; an unknown value gives 422 automatically
    task_status: Annotated[TaskStatus | None, Query(alias="status")] = None,
) -> list[TaskRead]:
    return [
        TaskRead.model_validate(task, from_attributes=True)
        for task in service.list_tasks(task_status)
    ]
