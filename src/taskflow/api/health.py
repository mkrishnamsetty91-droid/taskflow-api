"""Health endpoints.

GET /health        liveness: the app process is running (no database calls).
GET /health/ready  readiness: the app can reach MySQL and MongoDB. 503 if either is down,
                   so a load balancer or container platform stops sending traffic.
"""

from typing import Annotated, Any

from fastapi import APIRouter, Depends, Response, status
from pymongo.database import Database
from sqlalchemy.orm import Session

from taskflow.api.dependencies import get_mongo_database, get_session
from taskflow.db.checks import mongo_is_up, mysql_is_up

router = APIRouter(prefix="/health", tags=["health"])


@router.get("")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/ready")
def ready(
    response: Response,
    session: Annotated[Session, Depends(get_session)],
    database: Annotated[Database[dict[str, Any]], Depends(get_mongo_database)],
) -> dict[str, str]:
    mysql = "ok" if mysql_is_up(session) else "down"
    mongo = "ok" if mongo_is_up(database) else "down"
    all_up = mysql == "ok" and mongo == "ok"
    if not all_up:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return {"status": "ok" if all_up else "down", "mysql": mysql, "mongo": mongo}
