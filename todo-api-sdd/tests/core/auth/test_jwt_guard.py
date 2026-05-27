import pytest
from flask import Flask, g, jsonify
from src.core.auth.jwt_service import create_token


@pytest.fixture
def app():
    app = Flask(__name__)
    app.config["TESTING"] = True

    from src.core.auth.jwt_guard import require_auth

    @app.route("/protected")
    @require_auth
    def protected():
        return jsonify({"user_id": g.user_id})

    return app


@pytest.fixture
def client(app):
    with app.test_client() as c:
        yield c


def test_require_auth_returns_401_without_header(client):
    response = client.get("/protected")
    assert response.status_code == 401


def test_require_auth_returns_401_for_malformed_header(client):
    response = client.get("/protected", headers={"Authorization": "Token abc"})
    assert response.status_code == 401


def test_require_auth_returns_401_for_invalid_token(client):
    response = client.get("/protected", headers={"Authorization": "Bearer not.a.token"})
    assert response.status_code == 401


def test_require_auth_sets_user_id_for_valid_token(client):
    token = create_token(42)
    response = client.get("/protected", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.get_json()["user_id"] == 42
