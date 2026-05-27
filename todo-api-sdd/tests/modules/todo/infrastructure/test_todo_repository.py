import pytest
from tinydb import TinyDB
from tinydb.storages import MemoryStorage
from src.modules.todo.infrastructure.todo_repository import TodoRepository


@pytest.fixture
def repo():
    db = TinyDB(storage=MemoryStorage)
    return TodoRepository(db)


def test_create_returns_todo_with_id(repo):
    todo = repo.create("Buy milk", "From the store", "pending", user_id=1)
    assert todo.id is not None
    assert todo.title == "Buy milk"
    assert todo.description == "From the store"
    assert todo.status == "pending"
    assert todo.user_id == 1


def test_list_returns_only_todos_for_user(repo):
    repo.create("T1", "D1", "pending", user_id=1)
    repo.create("T2", "D2", "done", user_id=2)
    result = repo.list(user_id=1)
    assert len(result) == 1
    assert result[0].title == "T1"


def test_list_returns_empty_when_no_todos_for_user(repo):
    repo.create("T1", "D1", "pending", user_id=2)
    assert repo.list(user_id=1) == []


def test_get_returns_todo_by_id_for_owner(repo):
    created = repo.create("T1", "D1", "pending", user_id=1)
    found = repo.get(created.id, user_id=1)
    assert found.title == "T1"
    assert found.id == created.id


def test_get_returns_none_for_wrong_owner(repo):
    created = repo.create("T1", "D1", "pending", user_id=1)
    assert repo.get(created.id, user_id=2) is None


def test_get_returns_none_for_missing_id(repo):
    assert repo.get(9999, user_id=1) is None


def test_update_changes_fields_for_owner(repo):
    created = repo.create("T1", "D1", "pending", user_id=1)
    updated = repo.update(created.id, user_id=1, data={"status": "done"})
    assert updated.status == "done"
    assert updated.title == "T1"


def test_update_returns_none_for_wrong_owner(repo):
    created = repo.create("T1", "D1", "pending", user_id=1)
    assert repo.update(created.id, user_id=2, data={"status": "done"}) is None


def test_update_returns_none_for_missing_id(repo):
    assert repo.update(9999, user_id=1, data={"status": "done"}) is None


def test_delete_removes_todo_for_owner(repo):
    created = repo.create("T1", "D1", "pending", user_id=1)
    result = repo.delete(created.id, user_id=1)
    assert result is True
    assert repo.get(created.id, user_id=1) is None


def test_delete_returns_false_for_wrong_owner(repo):
    created = repo.create("T1", "D1", "pending", user_id=1)
    assert repo.delete(created.id, user_id=2) is False


def test_delete_returns_false_for_missing_id(repo):
    assert repo.delete(9999, user_id=1) is False
