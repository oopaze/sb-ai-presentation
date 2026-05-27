import pytest
import bcrypt
from unittest.mock import MagicMock
from werkzeug.exceptions import Unauthorized
from flask import Flask
from src.modules.auth.use_cases.login import LoginUseCase


@pytest.fixture
def app():
    return Flask(__name__)


@pytest.fixture
def hashed_password():
    return bcrypt.hashpw(b"secret", bcrypt.gensalt()).decode()


def test_login_returns_token_for_valid_credentials(app, hashed_password):
    repo = MagicMock()
    repo.find_by_email.return_value = MagicMock(id=1, password_hash=hashed_password)

    with app.app_context():
        result = LoginUseCase(repo).execute("a@b.com", "secret")

    assert "token" in result
    assert isinstance(result["token"], str)


def test_login_aborts_401_for_unknown_email(app):
    repo = MagicMock()
    repo.find_by_email.return_value = None

    with app.app_context():
        with pytest.raises(Unauthorized):
            LoginUseCase(repo).execute("x@y.com", "secret")


def test_login_aborts_401_for_wrong_password(app, hashed_password):
    repo = MagicMock()
    repo.find_by_email.return_value = MagicMock(id=1, password_hash=hashed_password)

    with app.app_context():
        with pytest.raises(Unauthorized):
            LoginUseCase(repo).execute("a@b.com", "wrongpassword")
