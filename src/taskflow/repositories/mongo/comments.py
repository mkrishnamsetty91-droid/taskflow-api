"""MongoDB storage for comments (collection "comments"), with PyMongo."""

from typing import Any

from pymongo.database import Database

from taskflow.domain import Comment
from taskflow.repositories.mongo._time import as_utc, now_utc_ms


def _to_domain(document: dict[str, Any]) -> Comment:
    """Convert a Mongo document into the domain dataclass, so services never see PyMongo."""
    return Comment(
        id=str(document["_id"]),  # ObjectId -> text
        task_id=document["task_id"],
        author_id=document["author_id"],
        text=document["text"],
        created_at=as_utc(document["created_at"]),
    )


class MongoCommentRepository:
    def __init__(self, database: Database[dict[str, Any]]) -> None:
        self.collection = database["comments"]

    def add(self, task_id: int, author_id: int, text: str) -> Comment:
        document: dict[str, Any] = {
            "task_id": task_id,
            "author_id": author_id,
            "text": text,
            "created_at": now_utc_ms(),
        }
        self.collection.insert_one(document)  # MongoDB adds "_id" to the dict
        return _to_domain(document)

    def list_for_task(self, task_id: int) -> list[Comment]:
        # find({"task_id": 1}) in mongosh; oldest first (ObjectIds grow over time)
        cursor = self.collection.find({"task_id": task_id}).sort(
            [("created_at", 1), ("_id", 1)]
        )
        return [_to_domain(document) for document in cursor]
