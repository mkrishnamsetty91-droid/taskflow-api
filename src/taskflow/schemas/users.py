from datetime import datetime

from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    name: str=Field(min_length = 3,max_length = 100)
    email: EmailStr


class UserRead(BaseModel):
    name: str
    email: EmailStr
    id:int
    created_at: datetime