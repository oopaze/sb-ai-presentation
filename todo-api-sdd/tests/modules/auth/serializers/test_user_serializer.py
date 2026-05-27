from unittest.mock import MagicMock
from src.modules.auth.serializers.user_serializer import UserSerializer


def test_serialize_returns_id_and_email():
    user = MagicMock(id=1, email="a@b.com")
    result = UserSerializer().serialize(user)
    assert result == {"id": 1, "email": "a@b.com"}


def test_serialize_does_not_expose_password_hash():
    user = MagicMock(id=1, email="a@b.com", password_hash="secret")
    result = UserSerializer().serialize(user)
    assert "password_hash" not in result
