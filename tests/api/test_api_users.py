import pytest
import requests
from utils.logger import get_logger

logger = get_logger("API_Tests")
BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.mark.api
def test_get_users_list():
    logger.info("Ejecutando GET /users")
    response = requests.get(f"{BASE_URL}/users")

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "email" in data[0]

@pytest.mark.api
def test_create_user():
    logger.info("Ejecutando POST /users")
    payload = {
        "name": "Leonardo Zurias",
        "username": "lzurias_qa",
        "email": "leonardo.qa@example.com"
    }
    response = requests.post(f"{BASE_URL}/users", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["name"] == payload["name"]
    assert "id" in data

@pytest.mark.api
def test_delete_user():
    logger.info("Ejecutando DELETE /users/1")
    response = requests.delete(f"{BASE_URL}/users/1")

    assert response.status_code == 200