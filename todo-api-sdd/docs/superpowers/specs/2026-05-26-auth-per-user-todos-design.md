# Auth + Per-User Todos — Design

**Date:** 2026-05-26
**Status:** Approved

## Summary

Add JWT authentication and per-user todo isolation to the existing Flask + TinyDB API. Users register and login via dedicated endpoints. Every todo operation is scoped to the authenticated user — a user cannot see or mutate another user's todos.

## Architecture

Two groups of changes:

### New module: `src/modules/auth/`

Mirrors the existing `todo` module structure.

```
src/modules/auth/
├── domain/user.py
├── infrastructure/user_repository.py
├── use_cases/register.py
├── use_cases/login.py
├── serializers/user_serializer.py
├── container.py
└── router.py
```

### New shared infrastructure: `src/core/auth/`

Lives alongside `src/core/extensions/` as a shared concern.

```
src/core/auth/
├── jwt_service.py    # create_token(user_id) / decode_token(token)
└── jwt_guard.py      # @require_auth decorator → sets g.user_id
```

### Modified files

- `src/modules/todo/domain/todo.py` — adds `user_id` field
- `src/modules/todo/infrastructure/todo_repository.py` — all methods filter by `user_id`
- `src/modules/todo/use_cases/*.py` — receive `user_id` as parameter
- `src/modules/todo/router.py` — applies `@require_auth`, reads `g.user_id`
- `src/core/extensions/routes.py` — registers auth blueprint at `/auth`

## Data Model

**TinyDB `users` table:**
```json
{ "email": "user@example.com", "password_hash": "$2b$12$..." }
```
Password stored as a bcrypt hash. Never in plain text.

**TinyDB `todos` table** (new field):
```json
{ "title": "...", "description": "...", "status": "pending", "user_id": 1 }
```
`user_id` is the `doc_id` of the user in the `users` table.

## Auth Flow

### Registration
```
POST /auth/register  { email, password }
  → validate email is unique
  → hash password with bcrypt
  → insert into users table
  → return { id, email }  (201)
  → 400 if email already registered
```

### Login
```
POST /auth/login  { email, password }
  → lookup user by email
  → verify bcrypt hash
  → create JWT: { user_id, exp: now + 24h }
  → return { token }  (200)
  → 401 if email not found or password wrong
```

### Protected request
```
GET /todos/  Authorization: Bearer <token>
  → @require_auth extracts Authorization header
  → jwt_service.decode_token(token) → user_id
  → g.user_id = user_id
  → route handler passes g.user_id to use case
  → 401 if header missing, token invalid, or token expired
```

## Todo Module Changes

### `Todo` entity
Adds `user_id` as a required field:
```python
class Todo:
    def __init__(self, title, description, status, user_id, id=None):
```

### `TodoRepository`
All methods scope queries to `user_id`. Attempting to access a todo owned by another user returns `None`/`False` — identical to "not found":

```python
def list(self, user_id): ...
def get(self, id, user_id): ...
def create(self, title, description, status, user_id): ...
def update(self, id, user_id, data): ...
def delete(self, id, user_id): ...
```

### Use cases
Each use case receives `user_id` and passes it to the repository. No ownership logic lives in the use case layer.

### Router
`@require_auth` applied to all todo routes. `g.user_id` extracted and forwarded to the use case:
```python
@todo_bp.route("/", methods=["GET"])
@require_auth
def list_todos():
    result = get_container().list_todo_use_case().execute(g.user_id)
```

## `@require_auth` Decorator

Lives in `src/core/auth/jwt_guard.py`. Wraps any route:
1. Reads `Authorization: Bearer <token>` header → 401 if missing
2. Calls `jwt_service.decode_token(token)` → 401 if invalid or expired
3. Sets `g.user_id = decoded["user_id"]`
4. Calls the wrapped route function

## Dependencies

Add to `requirements.txt`:
- `PyJWT` — JWT creation and validation
- `bcrypt` — password hashing

## Testing

### New unit tests
```
tests/modules/auth/
├── domain/test_user.py
├── infrastructure/test_user_repository.py
├── use_cases/test_register.py
└── use_cases/test_login.py
```

### Integration tests (added to `tests/test_api.py`)
- `POST /auth/register` — success (201), duplicate email → 400
- `POST /auth/login` — success (200), wrong password → 401, unknown email → 401
- All `/todos/*` endpoints without token → 401
- All `/todos/*` endpoints with valid token → normal behaviour
- User A cannot read or mutate User B's todos → 404

### Updated tests
Existing todo use case tests and `test_api.py` updated to supply `user_id` where required.
