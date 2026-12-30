"""Database engine and session factory for MySQL.

engine:       created once when this module is imported; owns the connection pool.
SessionLocal: call SessionLocal() to get a new Session (one unit of work) that
              borrows a connection from the engine's pool.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from taskflow.config import Settings

settings = Settings()  # reads MYSQL_URL from .env; the password never appears in code

# Engine: knows WHERE the database is (the URL) and keeps a pool of open connections.
# Creating it does not connect yet; the first connection opens on first use.
# pool_pre_ping=True: test a pooled connection before lending it, so a connection
# MySQL closed while idle is replaced instead of failing with "MySQL server has gone away".
engine = create_engine(settings.mysql_url, pool_pre_ping=True)

# Session factory: SessionLocal() makes a new Session that borrows a connection from engine.
SessionLocal = sessionmaker(bind=engine)
