from src.modules.todo.domain.todo import Todo
from src.modules.todo.serializers.todo_serializer import TodoSerializer


def test_serialize_returns_dict():
    todo = Todo(id=1, title="Buy milk", description="From the store", status="pending", user_id=1)
    result = TodoSerializer().serialize(todo)
    assert result == {
        "id": 1,
        "title": "Buy milk",
        "description": "From the store",
        "status": "pending",
    }


def test_serialize_many_returns_list_of_dicts():
    todos = [
        Todo(id=1, title="T1", description="D1", status="pending", user_id=1),
        Todo(id=2, title="T2", description="D2", status="done", user_id=1),
    ]
    result = TodoSerializer().serialize_many(todos)
    assert len(result) == 2
    assert result[0]["id"] == 1
    assert result[1]["id"] == 2


def test_serialize_many_returns_empty_list_for_no_todos():
    assert TodoSerializer().serialize_many([]) == []
