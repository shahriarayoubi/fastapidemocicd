from datetime import UTC, date, datetime
from uuid import UUID, uuid4

from fastapi import APIRouter, HTTPException

from app.models import User, UserCreate

router = APIRouter(prefix="/users", tags=["users"])

_users: list[User] = [
    User(
        id=UUID("11111111-1111-1111-1111-111111111111"),
        first_name="Alice",
        last_name="Smith",
        date_of_birth=date(1990, 5, 14),
        registered_at=date(2024, 1, 10),
    ),
    User(
        id=UUID("22222222-2222-2222-2222-222222222222"),
        first_name="Bob",
        last_name="Jones",
        date_of_birth=date(1985, 11, 3),
        registered_at=date(2024, 3, 22),
    ),
]


def get_users_store() -> list[User]:
    return _users


def get_user_by_id(user_id: UUID) -> User | None:
    for user in get_users_store():
        if user.id == user_id:
            return user
    return None


@router.get("", response_model=list[User])
def get_all_users():
    return get_users_store()


@router.get("/{user_id}", response_model=User)
def get_user(user_id: UUID):
    user = get_user_by_id(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.post("", response_model=User, status_code=201)
def create_user(user_create: UserCreate):
    user = User(
        id=uuid4(),
        first_name=user_create.first_name,
        last_name=user_create.last_name,
        date_of_birth=user_create.date_of_birth,
        registered_at=datetime.now(UTC).date(),
    )
    get_users_store().append(user)
    return user
