"""Business rules for projects. Knows nothing about HTTP."""

from taskflow.domain import Project
from taskflow.repositories.base import ProjectRepository, UserRepository
from taskflow.services.users import UserNotFound


class ProjectNotFound(Exception):
    """Raised when no project has the given id."""


class ProjectService:
    def __init__(self, projects: ProjectRepository, users: UserRepository) -> None:
        # two repositories: projects to save and read, users to check the owner exists
        self.projects = projects
        self.users = users

    def create_project(self, name: str, owner_id: int) -> Project:
        # Rule: the owner must exist (checked here, so the client gets 404, not a database error)
        if self.users.get(owner_id) is None:
            raise UserNotFound(owner_id)
        return self.projects.add(name, owner_id)

    def get_project(self, project_id: int) -> Project:
        project = self.projects.get(project_id)
        if project is None:
            raise ProjectNotFound(project_id)
        return project
