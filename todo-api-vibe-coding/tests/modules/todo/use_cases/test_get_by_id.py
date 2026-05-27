import pytest
from unittest.mock import MagicMock
from werkzeug.exceptions import NotFound

from src.modules.todo.use_cases.get_by_id import GetTodoByIdUseCase


def test_execute_returns_serialized_todo():
    repo = MagicMock()
    serializer = MagicMock()
    todo = MagicMock()
    repo.get.return_value = todo
    serializer.serialize.return_value = {"id": 1, "title": "Buy milk"}

    result = GetTodoByIdUseCase(repo, serializer).execute(1, user_id=42)

    repo.get.assert_called_once_with(1, 42)
    serializer.serialize.assert_called_once_with(todo)
    assert result == {"id": 1, "title": "Buy milk"}


def test_execute_raises_404_when_not_found():
    repo = MagicMock()
    serializer = MagicMock()
    repo.get.return_value = None

    with pytest.raises(NotFound):
        GetTodoByIdUseCase(repo, serializer).execute(999, user_id=42)
