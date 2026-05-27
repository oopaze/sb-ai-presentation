import pytest
from tinydb import TinyDB
from tinydb.storages import MemoryStorage
from app import create_app


@pytest.fixture
def app():
    return create_app(test_config={"db": TinyDB(storage=MemoryStorage)})


@pytest.fixture
def client(app):
    with app.test_client() as c:
        yield c


@pytest.fixture
def auth_headers(client):
    client.post("/auth/register", json={"username": "testuser", "password": "pass123"})
    resp = client.post("/auth/login", json={"username": "testuser", "password": "pass123"})
    token = resp.get_json()["token"]
    return {"Authorization": f"Bearer {token}"}
