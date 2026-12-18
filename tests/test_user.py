from fastapi.testclient import TestClient


INITIAL_USERS = [
    {"id": 1, "name": "Ivan Ivanov", "age": 20, "male": True},
    {"id": 2, "name": "Petr Petrov", "age": 21, "male": True},
]


def test_find_user_by_id(client: TestClient):
    result = client.get(f"/api/v1/users/{INITIAL_USERS[0]['id']}")

    assert result.status_code == 200
    assert result.json() == INITIAL_USERS[0]


def test_user_does_not_exist(client: TestClient):
    result = client.get("/api/v1/users/999")

    assert result.status_code == 404
    assert result.json() == {"detail": "User not found"}


def test_retrieve_users_list(client: TestClient):
    result = client.get("/api/v1/users/")

    assert result.status_code == 200

    actual_users = sorted(result.json(), key=lambda item: item["id"])
    assert actual_users == INITIAL_USERS


def test_add_new_user(client: TestClient):
    new_user = {
        "name": "Alexander Sidorov",
        "age": 19,
        "male": True,
    }

    result = client.post("/api/v1/users/", json=new_user)

    assert result.status_code == 201
    assert result.json() == 3

    created_user = client.get("/api/v1/users/3")

    assert created_user.status_code == 200
    assert created_user.json() == {
        "id": 3,
        **new_user,
    }


def test_change_user_information(client: TestClient):
    updated_data = {
        "name": "Ivan Ivanovich Ivanov",
        "age": 22,
    }

    result = client.put("/api/v1/users/1", json=updated_data)

    assert result.status_code == 204
    assert result.text == ""

    updated_user = client.get("/api/v1/users/1")

    assert updated_user.status_code == 200
    assert updated_user.json() == {
        "id": 1,
        "name": "Ivan Ivanovich Ivanov",
        "age": 22,
        "male": True,
    }


def test_remove_user(client: TestClient):
    result = client.delete(
        "/api/v1/users",
        params={"user_id": 2},
    )

    assert result.status_code == 204
    assert result.text == ""

    deleted_user = client.get("/api/v1/users/2")

    assert deleted_user.status_code == 404
    assert deleted_user.json() == {"detail": "User not found"}


def test_reject_user_with_invalid_age(client: TestClient):
    invalid_user = {
        "name": "Test User",
        "age": -1,
        "male": True,
    }

    result = client.post("/api/v1/users/", json=invalid_user)

    assert result.status_code == 422