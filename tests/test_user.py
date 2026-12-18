"""Regression tests adapted from Lab 4 to the Lab 6 users REST API."""

from fastapi.testclient import TestClient


INITIAL_USERS = [
    {"id": 1, "name": "Ivan Ivanov", "age": 20, "male": True},
    {"id": 2, "name": "Petr Petrov", "age": 21, "male": True},
]


def test_get_existing_user(client: TestClient):
    """Getting an existing user returns the expected user data."""
    response = client.get("/api/v1/users/1")

    assert response.status_code == 200
    assert response.json() == INITIAL_USERS[0]


def test_get_nonexistent_user(client: TestClient):
    """Getting a missing user returns HTTP 404."""
    response = client.get("/api/v1/users/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_get_all_users(client: TestClient):
    """The collection endpoint returns the initial users."""
    response = client.get("/api/v1/users/")

    assert response.status_code == 200
    assert sorted(response.json(), key=lambda user: user["id"]) == INITIAL_USERS


def test_create_user_with_valid_data(client: TestClient):
    """Creating a valid user returns its ID and makes it retrievable."""
    new_user = {"name": "Alexander Sidorov", "age": 19, "male": True}
    response = client.post("/api/v1/users/", json=new_user)

    assert response.status_code == 201
    assert response.json() == 3

    created_response = client.get("/api/v1/users/3")
    assert created_response.status_code == 200
    assert created_response.json() == {"id": 3, **new_user}


def test_update_user_data(client: TestClient):
    """Updating a user's fields returns 204 and persists the new values."""
    changed_data = {"name": "Ivan Ivanovich Ivanov", "age": 22}
    response = client.put("/api/v1/users/1", json=changed_data)

    assert response.status_code == 204
    assert response.text == ""

    updated_response = client.get("/api/v1/users/1")
    assert updated_response.status_code == 200
    assert updated_response.json() == {
        "id": 1,
        "name": "Ivan Ivanovich Ivanov",
        "age": 22,
        "male": True,
    }


def test_delete_user(client: TestClient):
    """Deleting a user returns 204 and subsequent retrieval returns 404."""
    response = client.delete("/api/v1/users", params={"user_id": 2})

    assert response.status_code == 204
    assert response.text == ""

    deleted_response = client.get("/api/v1/users/2")
    assert deleted_response.status_code == 404
    assert deleted_response.json() == {"detail": "User not found"}


def test_create_user_with_negative_age_is_rejected(client: TestClient):
    """Age validation rejects a negative value with HTTP 422."""
    invalid_user = {"name": "Test User", "age": -1, "male": True}
    response = client.post("/api/v1/users/", json=invalid_user)

    assert response.status_code == 422
