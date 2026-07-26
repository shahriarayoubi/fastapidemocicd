from datetime import date
from uuid import UUID

from pydantic import BaseModel


class User(BaseModel):
    id: UUID
    first_name: str
    last_name: str
    date_of_birth: date
    registered_at: date


class UserCreate(BaseModel):
    first_name: str
    last_name: str
    date_of_birth: date
