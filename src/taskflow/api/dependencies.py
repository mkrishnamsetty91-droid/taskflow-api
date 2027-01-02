"""Providers that FastAPI calls to build what each endpoint needs.

Per request: get_session -> get_user_repository -> get_user_service -> endpoint.
Tests replace get_user_repository with an in-memory one (see tests/conftest.py).
"""

from collections.abc import Iterator
from typing import Annotated, Any

from fastapi import Depends
from pymongo.database import Database
from sqlalchemy.orm import Session

from taskflow.db.mongo import get_database
from taskflow.db.session import SessionLocal
from taskflow.repositories.base import (
    ActivityRepository,
    CommentRepository,
    ProjectRepository,
    TaskRepository,
    UserRepository,
)
from taskflow.repositories.mongo.activity import MongoActivityRepository
from taskflow.repositories.mongo.comments import MongoCommentRepository
from taskflow.repositories.sql.projects import SqlProjectRepository
from taskflow.repositories.sql.tasks import SqlTaskRepository
from taskflow.repositories.sql.users import SqlUserRepository
from taskflow.services.comments import CommentService
from taskflow.services.projects import ProjectService
from taskflow.services.tasks import TaskService
from taskflow.services.users import UserService


def get_session() -> Iterator[Session]:
    """One Session per request, closed when the response is done."""
    with SessionLocal() as session:  # opens the session; closes it when the block ends
        yield session  # FastAPI runs the request here, then comes back to close


def get_mongo_database() -> Database[dict[str, Any]]:
    """The app's Mongo database. No yield: the client is shared and stays open."""
    return get_database()


def get_user_repository(
    session: Annotated[Session, Depends(get_session)],
) -> UserRepository:
    return SqlUserRepository(session)


# The parameter type is the interface (UserRepository), not a concrete class,
# so the service works the same whether the repository is SQL or in-memory.
def get_user_service(
    repository: Annotated[UserRepository, Depends(get_user_repository)],
) -> UserService:
    return UserService(repository)


# ---- Projects: same pattern as users ----


def get_project_repository(
    session: Annotated[Session, Depends(get_session)],
) -> ProjectRepository:
    return SqlProjectRepository(session)


def get_project_service(
    projects: Annotated[ProjectRepository, Depends(get_project_repository)],
    users: Annotated[UserRepository, Depends(get_user_repository)],
) -> ProjectService:
    # the service needs users to check that the owner exists
    return ProjectService(projects, users)


# ---- Tasks: same pattern as projects ----


def get_task_repository(
    session: Annotated[Session, Depends(get_session)],
) -> TaskRepository:
    return SqlTaskRepository(session)


# ---- Activity and comments: MongoDB ----


def get_activity_repository(
    database: Annotated[Database[dict[str, Any]], Depends(get_mongo_database)],
) -> ActivityRepository:
    return MongoActivityRepository(database)


def get_comment_repository(
    database: Annotated[Database[dict[str, Any]], Depends(get_mongo_database)],
) -> CommentRepository:
    return MongoCommentRepository(database)


def get_task_service(
    tasks: Annotated[TaskRepository, Depends(get_task_repository)],
    projects: Annotated[ProjectRepository, Depends(get_project_repository)],
    activity: Annotated[ActivityRepository, Depends(get_activity_repository)],
) -> TaskService:
    # projects: to check that the project exists; activity: to record "task_created"
    return TaskService(tasks, projects, activity)


def get_comment_service(
    comments: Annotated[CommentRepository, Depends(get_comment_repository)],
    activity: Annotated[ActivityRepository, Depends(get_activity_repository)],
    tasks: Annotated[TaskRepository, Depends(get_task_repository)],
    users: Annotated[UserRepository, Depends(get_user_repository)],
) -> CommentService:
    # tasks and users live in MySQL: the service checks they exist (MongoDB cannot)
    return CommentService(comments, activity, tasks, users)
