import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_user():
    response = requests.get(f"{BASE_URL}/users/2", timeout=15)
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, dict)
    for field in ("id", "name", "username", "email"):
        assert field in data

    assert data["id"] == 2
    assert isinstance(data["name"], str) and len(data["name"]) > 0
    assert isinstance(data["email"], str) and "@" in data["email"]


def test_post_create_user():
    payload = {
        "name": "Dmitry Orlov",
        "username": "dorlov",
        "email": "d.orlov@mailtest.org",
    }
    response = requests.post(f"{BASE_URL}/users", json=payload, timeout=15)
    assert response.status_code == 201

    data = response.json()
    assert isinstance(data, dict)
    for field in ("id", "name", "username", "email"):
        assert field in data

    assert isinstance(data["id"], int)
    assert data["name"] == payload["name"]
    assert data["username"] == payload["username"]
    assert data["email"] == payload["email"]


def test_put_update_user():
    payload = {
        "name": "Dmitry Morozov",
        "username": "dmorozov",
        "email": "d.morozov@mailtest.org",
    }
    response = requests.put(f"{BASE_URL}/users/2", json=payload, timeout=15)
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, dict)
    for field in ("id", "name", "username", "email"):
        assert field in data

    assert data["id"] == 2
    assert data["name"] == payload["name"]
    assert data["username"] == payload["username"]
    assert data["email"] == payload["email"]