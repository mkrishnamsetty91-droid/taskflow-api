"""MongoDB storage for task activity (collection "activity"), with PyMongo."""

from typing import Any

from pymongo.database import Database

from taskflow.domain import Activity
from taskflow.repositories.mongo._time import as_utc, now_utc_ms


def _to_domain(document: dict[str, Any]) -> Activity:
    return Activity(
        id=str(document["_id"]),
        task_id=document["task_id"],
        action=document["action"],
        created_at=as_utc(document["created_at"]),
    )


class MongoActivityRepository:
    def __init__(self, database: Database[dict[str, Any]]) -> None:
        self.collection = database["activity"]

    def add(self, task_id: int, action: str) -> Activity:
        document: dict[str, Any] = {
            "task_id": task_id,
            "action": action,
            "created_at": now_utc_ms(),
        }
        self.collection.insert_one(document)
        return _to_domain(document)

    def list_for_task(self, task_id: int) -> list[Activity]:
        cursor = self.collection.find({"task_id": task_id}).sort(
            [("created_at", 1), ("_id", 1)]
        )
        return [_to_domain(document) for document in cursor]
