from src.modules.auth.domain.user import User


def test_user_stores_fields():
    user = User(email="a@b.com", password_hash="hash123", id=1)
    assert user.id == 1
    assert user.email == "a@b.com"
    assert user.password_hash == "hash123"


def test_user_id_defaults_to_none():
    user = User(email="a@b.com", password_hash="hash")
    assert user.id is None
