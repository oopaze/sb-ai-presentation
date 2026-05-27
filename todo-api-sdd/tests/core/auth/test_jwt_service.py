import pytest
import jwt as pyjwt
from datetime import datetime, timedelta, timezone


def test_create_token_returns_string():
    from src.core.auth.jwt_service import create_token
    token = create_token(1)
    assert isinstance(token, str)


def test_decode_token_returns_user_id():
    from src.core.auth.jwt_service import create_token, decode_token
    token = create_token(42)
    payload = decode_token(token)
    assert payload["user_id"] == 42


def test_decode_token_raises_for_invalid_token():
    from src.core.auth.jwt_service import decode_token
    with pytest.raises(pyjwt.InvalidTokenError):
        decode_token("not.a.valid.token")


def test_decode_token_raises_for_expired_token():
    from src.core.auth.jwt_service import decode_token, SECRET_KEY, ALGORITHM
    payload = {"user_id": 1, "exp": datetime.now(timezone.utc) - timedelta(hours=1)}
    expired = pyjwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    with pytest.raises(pyjwt.ExpiredSignatureError):
        decode_token(expired)
