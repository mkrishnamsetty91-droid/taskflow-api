"""MongoDB client for the app, built from the same Settings as MySQL.

mongo_client: created once when this module is imported; keeps its own connection pool
              (like the SQLAlchemy engine). Creating it does not connect yet.
get_database(): the app's database, named by MONGO_DB (default "taskflow").
"""

from typing import Any

from pymongo import MongoClient
from pymongo.database import Database

from taskflow.config import Settings

settings = Settings()  # reads MONGO_URL and MONGO_DB from .env

# tz_aware=True: dates come back with their UTC time zone, like the ones we store.
# serverSelectionTimeoutMS: give up after 3 seconds when MongoDB is not running,
# instead of PyMongo's default 30 seconds.
mongo_client: MongoClient[dict[str, Any]] = MongoClient(
    settings.mongo_url, tz_aware=True, serverSelectionTimeoutMS=3000
)


def get_database() -> Database[dict[str, Any]]:
    return mongo_client[settings.mongo_db]
