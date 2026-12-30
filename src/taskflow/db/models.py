"""SQLAlchemy ORM models: Python classes that map to the MySQL tables in db/schema.sql.

These are separate from the domain dataclasses in taskflow/domain.py.
The SQL repository (Day 13) converts between the two.
"""

from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, String, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from taskflow.domain import TaskStatus


class Base(DeclarativeBase):
    """Parent class for every ORM model; collects their table definitions."""


class UserModel(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)  # INT AUTO_INCREMENT PRIMARY KEY
    email: Mapped[str] = mapped_column(
        String(255), unique=True
    )  # NOT NULL comes from Mapped[str]
    name: Mapped[str] = mapped_column(String(100))
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())


class ProjectModel(Base):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="RESTRICT"))
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())


class TaskModel(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id", ondelete="CASCADE")
    )
    title: Mapped[str] = mapped_column(String(100))
    status: Mapped[TaskStatus] = mapped_column(
        # store the values ("todo"), not the names ("TODO"), to match the MySQL ENUM
        Enum(TaskStatus, values_callable=lambda e: [m.value for m in e]),
        server_default="todo",
    )
    # int | None means NULL is allowed, which ON DELETE SET NULL needs
    assignee_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL")
    )
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
