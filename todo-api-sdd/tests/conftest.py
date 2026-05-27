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
