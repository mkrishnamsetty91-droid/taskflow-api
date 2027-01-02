"""Readiness checks: can the app reach each database right now?"""

from typing import Any

from pymongo.database import Database
from pymongo.errors import PyMongoError
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session


def mysql_is_up(session: Session) -> bool:
    try:
        session.execute(text("SELECT 1"))
    except SQLAlchemyError:
        return False
    return True


def mongo_is_up(database: Database[dict[str, Any]]) -> bool:
    try:
        database.command("ping")  # MongoDB's "SELECT 1"
    except PyMongoError:
        return False
    return True
