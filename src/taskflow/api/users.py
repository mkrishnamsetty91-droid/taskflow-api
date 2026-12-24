from fastapi import APIRouter

from taskflow.schemas.users import UserRead

router=APIRouter(prefix = "/users",tags = ["users"])


@router.get("")
def list_users() -> list[UserRead]:
    return []
