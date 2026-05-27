import pytest
from tinydb import TinyDB
from tinydb.storages import MemoryStorage
from src.modules.auth.infrastructure.user_repository import UserRepository


@pytest.fixture
def repo():
    db = TinyDB(storage=MemoryStorage)
    return UserRepository(db)


def test_create_returns_user_with_id(repo):
    user = repo.create("a@b.com", "hash123")
    assert user.id is not None
    assert user.email == "a@b.com"
    assert user.password_hash == "hash123"


def test_find_by_email_returns_user(repo):
    repo.create("a@b.com", "hash123")
    user = repo.find_by_email("a@b.com")
    assert user is not None
    assert user.email == "a@b.com"


def test_find_by_email_returns_none_for_unknown(repo):
    assert repo.find_by_email("x@y.com") is None


def test_find_by_email_returns_first_match(repo):
    repo.create("a@b.com", "hash1")
    user = repo.find_by_email("a@b.com")
    assert user.password_hash == "hash1"
