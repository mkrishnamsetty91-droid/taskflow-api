"""Business rules for tasks. Knows nothing about HTTP."""

from taskflow.domain import Task, TaskStatus
from taskflow.repositories.base import ProjectRepository, TaskRepository
from taskflow.services.projects import ProjectNotFound


class TaskService:
    def __init__(self, tasks: TaskRepository, projects: ProjectRepository) -> None:
        # two repositories: tasks to save and list, projects to check the project exists
        self.tasks = tasks
        self.projects = projects

    def create_task(self, project_id: int, title: str, status: TaskStatus) -> Task:
        # Rule: the project must exist (checked here, so the client gets 404, not a database error)
        if self.projects.get(project_id) is None:
            raise ProjectNotFound(project_id)
        return self.tasks.add(project_id, title, status)

    def list_tasks(self, status: TaskStatus | None = None) -> list[Task]:
        # No rule: an empty result is just [], not an error
        return self.tasks.list_all(status)
