from unittest.mock import MagicMock

from src.modules.todo.use_cases.create import CreateTodoUseCase


def test_execute_creates_and_returns_serialized_todo():
    repo = MagicMock()
    serializer = MagicMock()
    todo = MagicMock()
    repo.create.return_value = todo
    serializer.serialize.return_value = {"id": 1, "title": "Buy milk", "status": "pending"}

    result = CreateTodoUseCase(repo, serializer).execute("Buy milk", "From the store", "pending", user_id=42)

    repo.create.assert_called_once_with("Buy milk", "From the store", "pending", 42)
    serializer.serialize.assert_called_once_with(todo)
    assert result == {"id": 1, "title": "Buy milk", "status": "pending"}
