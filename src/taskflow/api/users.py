from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from taskflow.api.dependencies import get_user_service
from taskflow.schemas.users import UserCreate, UserRead
from taskflow.services.users import EmailAlreadyExists, UserNotFound, UserService

router = APIRouter(prefix="/users", tags=["users"])


@router.get("")
def list_users(
    service: Annotated[UserService, Depends(get_user_service)],
) -> list[UserRead]:
    return [
        UserRead.model_validate(user, from_attributes=True)
        for user in service.list_users()
    ]


@router.post("", status_code=status.HTTP_201_CREATED)
def create_user(
    payload: UserCreate, service: Annotated[UserService, Depends(get_user_service)]
) -> UserRead:
    try:
        user = service.create_user(payload.name, payload.email)
    except EmailAlreadyExists:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"A user with email {payload.email} already exists",
        ) from None
    return UserRead.model_validate(user, from_attributes=True)


@router.get("/{user_id}")
def get_user(
    user_id: int,
    service: Annotated[UserService, Depends(get_user_service)],
) -> UserRead:
    try:
        user = service.get_user(user_id)
    except UserNotFound:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User {user_id} not found",
        ) from None
    return UserRead.model_validate(user, from_attributes=True)
