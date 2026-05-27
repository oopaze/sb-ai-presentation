import pytest
import bcrypt
from unittest.mock import MagicMock
from werkzeug.exceptions import BadRequest
from flask import Flask
from src.modules.auth.use_cases.register import RegisterUseCase


@pytest.fixture
def app():
    return Flask(__name__)


def test_register_creates_user_and_returns_serialized(app):
    repo = MagicMock()
    serializer = MagicMock()
    repo.find_by_email.return_value = None
    repo.create.return_value = MagicMock()
    serializer.serialize.return_value = {"id": 1, "email": "a@b.com"}

    with app.app_context():
        result = RegisterUseCase(repo, serializer).execute("a@b.com", "secret")

    assert result == {"id": 1, "email": "a@b.com"}
    repo.create.assert_called_once()


def test_register_aborts_400_for_duplicate_email(app):
    repo = MagicMock()
    serializer = MagicMock()
    repo.find_by_email.return_value = MagicMock()

    with app.app_context():
        with pytest.raises(BadRequest):
            RegisterUseCase(repo, serializer).execute("a@b.com", "secret")

    repo.create.assert_not_called()


def test_register_stores_hashed_password(app):
    repo = MagicMock()
    serializer = MagicMock()
    repo.find_by_email.return_value = None
    repo.create.return_value = MagicMock()
    serializer.serialize.return_value = {}

    with app.app_context():
        RegisterUseCase(repo, serializer).execute("a@b.com", "mypassword")

    email, password_hash = repo.create.call_args[0]
    assert bcrypt.checkpw(b"mypassword", password_hash.encode())
