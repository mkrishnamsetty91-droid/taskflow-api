from fastapi import APIRouter, HTTPException, status

from taskflow.repositories.memory.users import InMemoryUserRepository
from taskflow.schemas.users import UserCreate, UserRead
from taskflow.services.users import EmailAlreadyExists, UserNotFound, UserService

router = APIRouter(prefix="/users", tags=["users"])

# One shared service for now. Day 9 replaces this with Depends.
_service = UserService(InMemoryUserRepository())


@router.get("")
def list_users() -> list[UserRead]:
    return [
        UserRead.model_validate(user, from_attributes=True)
        for user in _service.list_users()
    ]


@router.post("", status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate) -> UserRead:
    try:
        user = _service.create_user(payload.name, payload.email)
    except EmailAlreadyExists:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"A user with email {payload.email} already exists",
        ) from None
    return UserRead.model_validate(user, from_attributes=True)


@router.get("/{user_id}")
def get_user(user_id: int) -> UserRead:
    try:
        user = _service.get_user(user_id)
    except UserNotFound:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User {user_id} not found",
        ) from None
    return UserRead.model_validate(user, from_attributes=True)
