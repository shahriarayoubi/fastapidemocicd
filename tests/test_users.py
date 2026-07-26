from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_get_all_users_returns_200():
    response = client.get("/users/")
    assert response.status_code == 200


def test_get_all_users_returns_list():
    response = client.get("/users/")
    data = response.json()
    assert isinstance(data, list)


def test_get_all_users_contains_seed_data():
    response = client.get("/users/")
    data = response.json()
    assert len(data) >= 2


def test_user_has_required_fields():
    response = client.get("/users/")
    user = response.json()[0]
    assert "id" in user
    assert "first_name" in user
    assert "last_name" in user
    assert "date_of_birth" in user
