"""Request and response shapes for comments and activity."""

from datetime import datetime

from pydantic import BaseModel, Field


class CommentCreate(BaseModel):
    author_id: int
    text: str = Field(min_length=1, max_length=1000)  # "" gives 422


class CommentRead(BaseModel):
    id: str  # MongoDB ObjectId as text
    task_id: int
    author_id: int
    text: str
    created_at: datetime


class ActivityRead(BaseModel):
    id: str
    task_id: int
    action: str  # "task_created" or "comment_added"
    created_at: datetime
