"""Business rules for tasks. Knows nothing about HTTP."""

from taskflow.domain import Task, TaskStatus
from taskflow.repositories.base import (
    ActivityRepository,
    ProjectRepository,
    TaskRepository,
)
from taskflow.services.projects import ProjectNotFound


class TaskNotFound(Exception):
    """Raised when a task id does not exist."""


class TaskService:
    def __init__(
        self,
        tasks: TaskRepository,
        projects: ProjectRepository,
        activity: ActivityRepository,
    ) -> None:
        # tasks to save and list, projects to check the project exists,
        # activity to record what happened to the task (in MongoDB)
        self.tasks = tasks
        self.projects = projects
        self.activity = activity

    def create_task(self, project_id: int, title: str, status: TaskStatus) -> Task:
        # Rule: the project must exist (checked here, so the client gets 404, not a database error)
        if self.projects.get(project_id) is None:
            raise ProjectNotFound(project_id)
        task = self.tasks.add(project_id, title, status)
        self.activity.add(task.id, "task_created")
        return task

    def list_tasks(self, status: TaskStatus | None = None) -> list[Task]:
        # No rule: an empty result is just [], not an error
        return self.tasks.list_all(status)
