from starlette.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_get_all_users_returns_200():
    response = client.get("/users")
    assert response.status_code == 200


def test_get_all_users_returns_list():
    response = client.get("/users")
    data = response.json()
    assert isinstance(data, list)


def test_get_all_users_contains_seed_data():
    response = client.get("/users")
    data = response.json()
    assert len(data) >= 2


def test_user_has_required_fields():
    response = client.get("/users")
    user = response.json()[0]
    assert "id" in user
    assert "first_name" in user
    assert "last_name" in user
    assert "date_of_birth" in user
    assert "registered_at" in user


def test_get_user_by_id_returns_200():
    response = client.get("/users/11111111-1111-1111-1111-111111111111")
    assert response.status_code == 200
    assert response.json()["id"] == "11111111-1111-1111-1111-111111111111"


def test_get_user_by_id_returns_404_for_unknown_id():
    response = client.get("/users/99999999-9999-9999-9999-999999999999")
    assert response.status_code == 404


def test_get_user_by_id_returns_422_for_invalid_uuid():
    response = client.get("/users/not-a-uuid")
    assert response.status_code == 422


def test_create_user_returns_201():
    payload = {
        "first_name": "Carol",
        "last_name": "Davis",
        "date_of_birth": "1995-07-20",
    }
    response = client.post("/users", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["first_name"] == "Carol"
    assert data["last_name"] == "Davis"
    assert data["date_of_birth"] == "1995-07-20"
    assert "id" in data
    assert "registered_at" in data


def test_create_user_appears_in_get_all():
    payload = {
        "first_name": "Dave",
        "last_name": "Evans",
        "date_of_birth": "1988-02-02",
    }
    create_response = client.post("/users", json=payload)
    new_id = create_response.json()["id"]

    get_response = client.get("/users")
    ids = [user["id"] for user in get_response.json()]
    assert new_id in ids
