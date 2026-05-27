import pytest


@pytest.fixture
def auth_headers(client):
    client.post("/auth/register", json={"email": "user@test.com", "password": "password123"})
    response = client.post("/auth/login", json={"email": "user@test.com", "password": "password123"})
    token = response.get_json()["token"]
    return {"Authorization": f"Bearer {token}"}


# --- Auth endpoints ---

def test_register_returns_201(client):
    response = client.post("/auth/register", json={"email": "a@b.com", "password": "pass123"})
    assert response.status_code == 201
    data = response.get_json()
    assert data["email"] == "a@b.com"
    assert "id" in data
    assert "password_hash" not in data


def test_register_returns_400_for_duplicate_email(client):
    client.post("/auth/register", json={"email": "a@b.com", "password": "pass123"})
    response = client.post("/auth/register", json={"email": "a@b.com", "password": "other"})
    assert response.status_code == 400


def test_register_returns_400_when_fields_missing(client):
    response = client.post("/auth/register", json={"email": "a@b.com"})
    assert response.status_code == 400


def test_login_returns_200_with_token(client):
    client.post("/auth/register", json={"email": "a@b.com", "password": "pass123"})
    response = client.post("/auth/login", json={"email": "a@b.com", "password": "pass123"})
    assert response.status_code == 200
    assert "token" in response.get_json()


def test_login_returns_401_for_wrong_password(client):
    client.post("/auth/register", json={"email": "a@b.com", "password": "pass123"})
    response = client.post("/auth/login", json={"email": "a@b.com", "password": "wrong"})
    assert response.status_code == 401


def test_login_returns_401_for_unknown_email(client):
    response = client.post("/auth/login", json={"email": "x@y.com", "password": "pass"})
    assert response.status_code == 401


# --- Todo routes require auth ---

def test_todo_routes_return_401_without_token(client):
    assert client.get("/todos/").status_code == 401
    assert client.post("/todos/", json={}).status_code == 401
    assert client.get("/todos/1").status_code == 401
    assert client.put("/todos/1", json={}).status_code == 401
    assert client.delete("/todos/1").status_code == 401


# --- Todo CRUD (authenticated) ---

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
        "title": "T1", "description": "D1", "status": "invalid",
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


def test_get_todo_returns_200(client, auth_headers):
    created = client.post("/todos/", json={
        "title": "Buy milk", "description": "From the store", "status": "pending",
    }, headers=auth_headers).get_json()
    response = client.get(f"/todos/{created['id']}", headers=auth_headers)
    assert response.status_code == 200
    assert response.get_json()["title"] == "Buy milk"


def test_get_todo_returns_404_for_missing(client, auth_headers):
    response = client.get("/todos/9999", headers=auth_headers)
    assert response.status_code == 404


def test_update_todo_returns_200(client, auth_headers):
    created = client.post("/todos/", json={
        "title": "Buy milk", "description": "From the store", "status": "pending",
    }, headers=auth_headers).get_json()
    response = client.put(f"/todos/{created['id']}", json={"status": "done"}, headers=auth_headers)
    assert response.status_code == 200
    assert response.get_json()["status"] == "done"


def test_update_todo_returns_404_for_missing(client, auth_headers):
    response = client.put("/todos/9999", json={"status": "done"}, headers=auth_headers)
    assert response.status_code == 404


def test_update_todo_returns_400_for_invalid_status(client, auth_headers):
    created = client.post("/todos/", json={
        "title": "T1", "description": "D1", "status": "pending",
    }, headers=auth_headers).get_json()
    response = client.put(f"/todos/{created['id']}", json={"status": "invalid"}, headers=auth_headers)
    assert response.status_code == 400


def test_delete_todo_returns_204(client, auth_headers):
    created = client.post("/todos/", json={
        "title": "Buy milk", "description": "From the store", "status": "pending",
    }, headers=auth_headers).get_json()
    response = client.delete(f"/todos/{created['id']}", headers=auth_headers)
    assert response.status_code == 204


def test_delete_todo_returns_404_for_missing(client, auth_headers):
    response = client.delete("/todos/9999", headers=auth_headers)
    assert response.status_code == 404


def test_deleted_todo_no_longer_appears_in_list(client, auth_headers):
    created = client.post("/todos/", json={
        "title": "Buy milk", "description": "From the store", "status": "pending",
    }, headers=auth_headers).get_json()
    client.delete(f"/todos/{created['id']}", headers=auth_headers)
    todos = client.get("/todos/", headers=auth_headers).get_json()
    assert all(t["id"] != created["id"] for t in todos)


# --- Per-user isolation ---

def test_user_cannot_see_another_users_todos(client):
    client.post("/auth/register", json={"email": "alice@test.com", "password": "pass"})
    alice_token = client.post("/auth/login", json={"email": "alice@test.com", "password": "pass"}).get_json()["token"]
    alice_headers = {"Authorization": f"Bearer {alice_token}"}

    client.post("/auth/register", json={"email": "bob@test.com", "password": "pass"})
    bob_token = client.post("/auth/login", json={"email": "bob@test.com", "password": "pass"}).get_json()["token"]
    bob_headers = {"Authorization": f"Bearer {bob_token}"}

    client.post("/todos/", json={"title": "Alice todo", "description": "D", "status": "pending"}, headers=alice_headers)

    bob_todos = client.get("/todos/", headers=bob_headers).get_json()
    assert bob_todos == []


def test_user_cannot_get_another_users_todo(client):
    client.post("/auth/register", json={"email": "alice@test.com", "password": "pass"})
    alice_token = client.post("/auth/login", json={"email": "alice@test.com", "password": "pass"}).get_json()["token"]
    alice_headers = {"Authorization": f"Bearer {alice_token}"}

    client.post("/auth/register", json={"email": "bob@test.com", "password": "pass"})
    bob_token = client.post("/auth/login", json={"email": "bob@test.com", "password": "pass"}).get_json()["token"]
    bob_headers = {"Authorization": f"Bearer {bob_token}"}

    created = client.post("/todos/", json={
        "title": "Alice todo", "description": "D", "status": "pending",
    }, headers=alice_headers).get_json()

    response = client.get(f"/todos/{created['id']}", headers=bob_headers)
    assert response.status_code == 404


def test_user_cannot_delete_another_users_todo(client):
    client.post("/auth/register", json={"email": "alice@test.com", "password": "pass"})
    alice_token = client.post("/auth/login", json={"email": "alice@test.com", "password": "pass"}).get_json()["token"]
    alice_headers = {"Authorization": f"Bearer {alice_token}"}

    client.post("/auth/register", json={"email": "bob@test.com", "password": "pass"})
    bob_token = client.post("/auth/login", json={"email": "bob@test.com", "password": "pass"}).get_json()["token"]
    bob_headers = {"Authorization": f"Bearer {bob_token}"}

    created = client.post("/todos/", json={
        "title": "Alice todo", "description": "D", "status": "pending",
    }, headers=alice_headers).get_json()

    response = client.delete(f"/todos/{created['id']}", headers=bob_headers)
    assert response.status_code == 404
