"""Business rules for comments and task activity. Knows nothing about HTTP.

Comments and activity live in MongoDB; tasks and users live in MySQL.
MongoDB has no foreign keys, so this service checks that the task and the author exist.
"""

from taskflow.domain import Activity, Comment
from taskflow.repositories.base import (
    ActivityRepository,
    CommentRepository,
    TaskRepository,
    UserRepository,
)
from taskflow.services.tasks import TaskNotFound
from taskflow.services.users import UserNotFound


class CommentService:
    def __init__(
        self,
        comments: CommentRepository,
        activity: ActivityRepository,
        tasks: TaskRepository,
        users: UserRepository,
    ) -> None:
        self.comments = comments
        self.activity = activity
        self.tasks = tasks
        self.users = users

    def _require_task(self, task_id: int) -> None:
        if self.tasks.get(task_id) is None:
            raise TaskNotFound(task_id)

    def add_comment(self, task_id: int, author_id: int, text: str) -> Comment:
        self._require_task(task_id)
        if self.users.get(author_id) is None:
            raise UserNotFound(author_id)
        comment = self.comments.add(task_id, author_id, text)
        self.activity.add(task_id, "comment_added")
        return comment

    def list_comments(self, task_id: int) -> list[Comment]:
        self._require_task(task_id)
        return self.comments.list_for_task(task_id)

    def list_activity(self, task_id: int) -> list[Activity]:
        self._require_task(task_id)
        return self.activity.list_for_task(task_id)
