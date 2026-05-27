import pytest
from unittest.mock import MagicMock
from werkzeug.exceptions import NotFound
from src.modules.todo.use_cases.update import UpdateTodoUseCase


def test_execute_updates_and_returns_serialized_todo():
    repo = MagicMock()
    serializer = MagicMock()
    todo = MagicMock()
    repo.update.return_value = todo
    serializer.serialize.return_value = {"id": 1, "status": "done"}

    result = UpdateTodoUseCase(repo, serializer).execute(1, user_id=1, data={"status": "done"})

    repo.update.assert_called_once_with(1, 1, {"status": "done"})
    serializer.serialize.assert_called_once_with(todo)
    assert result == {"id": 1, "status": "done"}


def test_execute_raises_404_when_not_found():
    repo = MagicMock()
    serializer = MagicMock()
    repo.update.return_value = None

    with pytest.raises(NotFound):
        UpdateTodoUseCase(repo, serializer).execute(999, user_id=1, data={"status": "done"})
