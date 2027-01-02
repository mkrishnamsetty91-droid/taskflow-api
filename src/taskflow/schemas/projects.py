from datetime import datetime

from pydantic import BaseModel, Field


class ProjectCreate(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    owner_id: int


class ProjectRead(BaseModel):
    id: int
    name: str
    owner_id: int
    created_at: datetime
