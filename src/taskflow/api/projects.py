"""HTTP endpoints for projects. Turns service exceptions into status codes."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from taskflow.api.dependencies import get_project_service
from taskflow.schemas.projects import ProjectCreate, ProjectRead
from taskflow.services.projects import ProjectNotFound, ProjectService
from taskflow.services.users import UserNotFound

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("", status_code=status.HTTP_201_CREATED)
def create_project(
    payload: ProjectCreate,
    service: Annotated[ProjectService, Depends(get_project_service)],
) -> ProjectRead:
    try:
        project = service.create_project(payload.name, payload.owner_id)
    except UserNotFound:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User {payload.owner_id} not found",
        ) from None
    return ProjectRead.model_validate(project, from_attributes=True)


@router.get("/{project_id}")
def get_project(
    project_id: int,
    service: Annotated[ProjectService, Depends(get_project_service)],
) -> ProjectRead:
    try:
        project = service.get_project(project_id)
    except ProjectNotFound:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Project {project_id} not found",
        ) from None
    return ProjectRead.model_validate(project, from_attributes=True)
