from datetime import date

from fastapi import APIRouter

from app.models import User

router = APIRouter(prefix="/users", tags=["users"])

_users: list[User] = [
    User(id=1, first_name="Alice", last_name="Smith", date_of_birth=date(1990, 5, 14)),
    User(id=2, first_name="Bob", last_name="Jones", date_of_birth=date(1985, 11, 3)),
]


def get_users_store() -> list[User]:
    return _users


@router.get("/", response_model=list[User])
def get_all_users():
    return get_users_store()
