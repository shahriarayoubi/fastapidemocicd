from datetime import date

from pydantic import BaseModel


class User(BaseModel):
    id: int
    first_name: str
    last_name: str
    date_of_birth: date
