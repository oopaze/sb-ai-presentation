import pytest


# --- Auth ---

def test_register_returns_201(client):
    response = client.post("/auth/register", json={"username": "alice", "password": "secret"})
    assert response.status_code == 201
    data = response.get_json()
    assert data["username"] == "alice"
    assert "id" in data


def test_register_returns_400_when_fields_missing(client):
    response = client.post("/auth/register", json={"username": "alice"})
    assert response.status_code == 400


def test_register_returns_409_for_duplicate_username(client):
    client.post("/auth/register", json={"username": "alice", "password": "secret"})
    response = client.post("/auth/register", json={"username": "alice", "password": "other"})
    assert response.status_code == 409


def test_login_returns_token(client):
    client.post("/auth/register", json={"username": "alice", "password": "secret"})
    response = client.post("/auth/login", json={"username": "alice", "password": "secret"})
    assert response.status_code == 200
    assert "token" in response.get_json()


def test_login_returns_401_for_wrong_password(client):
    client.post("/auth/register", json={"username": "alice", "password": "secret"})
    response = client.post("/auth/login", json={"username": "alice", "password": "wrong"})
    assert response.status_code == 401


def test_todo_endpoints_require_auth(client):
    assert client.get("/todos/").status_code == 401
    assert client.post("/todos/", json={}).status_code == 401


# --- Todos ---

def test_create_todo_returns_201(client, auth_headers):
    response = client.post("/todos/", json={
        "title": "Buy milk",
        "description": "From the store",
        "status": "pending",
    }, headers=auth_headers)
    assert response.status_code == 201
    data = response.get_json()
    assert data["id"] is not None
    assert data["title"] == "Buy milk"
    assert data["status"] == "pending"


def test_create_todo_returns_400_when_title_missing(client, auth_headers):
    response = client.post("/todos/", json={"description": "D1", "status": "pending"}, headers=auth_headers)
    assert response.status_code == 400
    assert "error" in response.get_json()


def test_create_todo_returns_400_when_description_missing(client, auth_headers):
    response = client.post("/todos/", json={"title": "T1", "status": "pending"}, headers=auth_headers)
    assert response.status_code == 400
    assert "error" in response.get_json()


def test_create_todo_returns_400_for_invalid_status(client, auth_headers):
    response = client.post("/todos/", json={
        "title": "T1",
        "description": "D1",
        "status": "invalid",
    }, headers=auth_headers)
    assert response.status_code == 400


def test_list_todos_returns_200(client, auth_headers):
    client.post("/todos/", json={"title": "T1", "description": "D1", "status": "pending"}, headers=auth_headers)
    client.post("/todos/", json={"title": "T2", "description": "D2", "status": "done"}, headers=auth_headers)
    response = client.get("/todos/", headers=auth_headers)
    assert response.status_code == 200
    assert len(response.get_json()) == 2


def test_list_todos_returns_empty_list(client, auth_headers):
    response = client.get("/todos/", headers=auth_headers)
    assert response.status_code == 200
    assert response.get_json() == []


def test_list_todos_only_shows_own_todos(client, auth_headers):
    client.post("/todos/", json={"title": "Mine", "description": "D", "status": "pending"}, headers=auth_headers)

    client.post("/auth/register", json={"username": "other", "password": "pass"})
    resp = client.post("/auth/login", json={"username": "other", "password": "pass"})
    other_headers = {"Authorization": f"Bearer {resp.get_json()['token']}"}
    client.post("/todos/", json={"title": "Theirs", "description": "D", "status": "pending"}, headers=other_headers)

    result = client.get("/todos/", headers=auth_headers).get_json()
    assert len(result) == 1
    assert result[0]["title"] == "Mine"


def test_get_todo_returns_200(client, auth_headers):
    created = client.post("/todos/", json={
        "title": "Buy milk",
        "description": "From the store",
        "status": "pending",
    }, headers=auth_headers).get_json()
    response = client.get(f"/todos/{created['id']}", headers=auth_headers)
    assert response.status_code == 200
    assert response.get_json()["title"] == "Buy milk"


def test_get_todo_returns_404_for_missing(client, auth_headers):
    response = client.get("/todos/9999", headers=auth_headers)
    assert response.status_code == 404


def test_update_todo_returns_200(client, auth_headers):
    created = client.post("/todos/", json={
        "title": "Buy milk",
        "description": "From the store",
        "status": "pending",
    }, headers=auth_headers).get_json()
    response = client.put(f"/todos/{created['id']}", json={"status": "done"}, headers=auth_headers)
    assert response.status_code == 200
    assert response.get_json()["status"] == "done"


def test_update_todo_returns_404_for_missing(client, auth_headers):
    response = client.put("/todos/9999", json={"status": "done"}, headers=auth_headers)
    assert response.status_code == 404


def test_update_todo_returns_400_for_invalid_status(client, auth_headers):
    created = client.post("/todos/", json={
        "title": "T1",
        "description": "D1",
        "status": "pending",
    }, headers=auth_headers).get_json()
    response = client.put(f"/todos/{created['id']}", json={"status": "invalid"}, headers=auth_headers)
    assert response.status_code == 400


def test_delete_todo_returns_204(client, auth_headers):
    created = client.post("/todos/", json={
        "title": "Buy milk",
        "description": "From the store",
        "status": "pending",
    }, headers=auth_headers).get_json()
    response = client.delete(f"/todos/{created['id']}", headers=auth_headers)
    assert response.status_code == 204


def test_delete_todo_returns_404_for_missing(client, auth_headers):
    response = client.delete("/todos/9999", headers=auth_headers)
    assert response.status_code == 404


def test_deleted_todo_no_longer_appears_in_list(client, auth_headers):
    created = client.post("/todos/", json={
        "title": "Buy milk",
        "description": "From the store",
        "status": "pending",
    }, headers=auth_headers).get_json()
    client.delete(f"/todos/{created['id']}", headers=auth_headers)
    todos = client.get("/todos/", headers=auth_headers).get_json()
    assert all(t["id"] != created["id"] for t in todos)
