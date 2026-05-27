# Todo Bounded Context — Design Spec

**Date:** 2026-05-26  
**Status:** Approved

---

## Overview

Complete the `todo` bounded context and expose a full CRUD REST API. The implementation follows the same pattern as the existing `health` module: a Flask Blueprint, a dependency-injector container, use cases, a TinyDB repository, and a serializers layer.

---

## Module Structure

```
src/modules/todo/
├── __init__.py
├── container.py
├── router.py
├── domain/
│   └── todo.py                  ← extend with id + status enum
├── infrastructure/
│   ├── __init__.py
│   └── todo_repository.py
├── serializers/
│   ├── __init__.py
│   └── todo_serializer.py
└── use_cases/
    ├── __init__.py
    ├── list.py                  ← fix existing bug
    ├── create.py
    ├── get_by_id.py
    ├── update.py
    └── delete.py
```

---

## Data Model

### `Todo` entity (`domain/todo.py`)

| Field       | Type   | Notes                                      |
|-------------|--------|--------------------------------------------|
| id          | int    | TinyDB `doc_id`, assigned on creation      |
| title       | str    | Required                                   |
| description | str    | Required                                   |
| status      | str    | Enum: `pending`, `in_progress`, `done`     |

The existing `Todo.__init__` is extended to accept `id` as an optional parameter (defaults to `None`).

---

## API Endpoints

All routes are registered under the `/todos` prefix.

| Method | Path          | Body                                   | Success       | Error  |
|--------|---------------|----------------------------------------|---------------|--------|
| POST   | `/todos`      | `{title, description, status}`         | 201 + todo    | 400    |
| GET    | `/todos`      | —                                      | 200 + list    | —      |
| GET    | `/todos/<id>` | —                                      | 200 + todo    | 404    |
| PUT    | `/todos/<id>` | `{title?, description?, status?}`      | 200 + todo    | 404    |
| DELETE | `/todos/<id>` | —                                      | 204           | 404    |

---

## Layers

### Repository (`infrastructure/todo_repository.py`)

Wraps TinyDB. Receives the `db` instance via constructor injection.

- `list() → list[Todo]`
- `get(id: int) → Todo | None`
- `create(title, description, status) → Todo`
- `update(id, data: dict) → Todo | None`
- `delete(id) → bool`

### Serializer (`serializers/todo_serializer.py`)

Converts `Todo` domain instances to plain dicts for JSON responses.

- `serialize(todo: Todo) → dict`
- `serialize_many(todos: list[Todo]) → list[dict]`

### Use Cases (`use_cases/`)

Each use case receives `todo_repository` and `todo_serializer` via constructor. Each exposes a single `execute(...)` method.

| File          | Method signature                                      |
|---------------|-------------------------------------------------------|
| `list.py`     | `execute() → list[dict]`                              |
| `create.py`   | `execute(title, description, status) → dict`          |
| `get_by_id.py`| `execute(id) → dict`  (raises 404 if not found)       |
| `update.py`   | `execute(id, data) → dict`  (raises 404 if not found) |
| `delete.py`   | `execute(id) → None`  (raises 404 if not found)       |

404 is raised via `flask.abort(404)`.

### Container (`container.py`)

Uses `dependency_injector.containers.DeclarativeContainer`. Receives the TinyDB `db` as a `providers.Object` and wires up the repository, serializer, and all five use cases as `providers.Factory`.

### Router (`router.py`)

Registers a `Blueprint` with the five routes. Each view function calls `container.<use_case>().execute(...)` and returns a `jsonify` response. The container's `db` provider is initialised from `current_app.config["db"]`.

### Wiring into core

`src/core/extensions/routes.py` is updated to import and call `register_todo_routes(app)` alongside the existing health routes.

---

## Error Handling

- Missing required fields on POST → 400 with `{"error": "..."}`.
- Invalid `status` value → 400.
- Non-existent id on GET/PUT/DELETE → `abort(404)`.

---

## Out of Scope

- Authentication / authorisation
- Pagination
- Input validation library (plain dict checks are sufficient)
