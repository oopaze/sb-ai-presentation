import pytest
from unittest.mock import MagicMock
from werkzeug.exceptions import NotFound

from src.modules.todo.use_cases.delete import DeleteTodoUseCase


def test_execute_deletes_todo():
    repo = MagicMock()
    repo.delete.return_value = True

    DeleteTodoUseCase(repo).execute(1, user_id=42)

    repo.delete.assert_called_once_with(1, 42)


def test_execute_raises_404_when_not_found():
    repo = MagicMock()
    repo.delete.return_value = False

    with pytest.raises(NotFound):
        DeleteTodoUseCase(repo).execute(999, user_id=42)
