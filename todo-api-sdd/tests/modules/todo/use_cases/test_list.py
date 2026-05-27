from unittest.mock import MagicMock
from src.modules.todo.use_cases.list import ListTodoUseCase


def test_execute_returns_serialized_todos():
    repo = MagicMock()
    serializer = MagicMock()
    todos = [MagicMock(), MagicMock()]
    repo.list.return_value = todos
    serializer.serialize_many.return_value = [{"id": 1}, {"id": 2}]

    result = ListTodoUseCase(repo, serializer).execute(user_id=1)

    repo.list.assert_called_once_with(1)
    serializer.serialize_many.assert_called_once_with(todos)
    assert result == [{"id": 1}, {"id": 2}]


def test_execute_returns_empty_list_when_no_todos():
    repo = MagicMock()
    serializer = MagicMock()
    repo.list.return_value = []
    serializer.serialize_many.return_value = []

    result = ListTodoUseCase(repo, serializer).execute(user_id=1)

    assert result == []
