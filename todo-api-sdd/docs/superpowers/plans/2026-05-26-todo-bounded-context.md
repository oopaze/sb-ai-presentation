# Todo Bounded Context Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Complete the todo bounded context with full CRUD (Create, List, Get, Update, Delete) exposed over a REST API at `/todos`.

**Architecture:** Follow the existing `health` module pattern — Flask Blueprint, `dependency_injector` container, use-case classes, TinyDB repository, and a serializers layer. The container is instantiated per-request inside `register_todo_routes` so the test database can be injected via `app.config["db"]` without touching module-level state.

**Tech Stack:** Python 3, Flask 3, TinyDB 4, dependency-injector 4, pytest

---

## File Map

| Action | Path | Responsibility |
|--------|------|----------------|
| MODIFY | `app.py` | Accept optional `test_config` dict |
| MODIFY | `src/core/extensions/db.py` | Skip db creation if already in config |
| MODIFY | `src/core/extensions/routes.py` | Register todo routes |
| MODIFY | `src/modules/todo/domain/todo.py` | Add `id` field |
| CREATE | `src/modules/todo/infrastructure/__init__.py` | Package marker |
| CREATE | `src/modules/todo/infrastructure/todo_repository.py` | TinyDB CRUD wrapper |
| CREATE | `src/modules/todo/serializers/__init__.py` | Package marker |
| CREATE | `src/modules/todo/serializers/todo_serializer.py` | Todo → dict |
| MODIFY | `src/modules/todo/use_cases/list.py` | Fix assignment bug |
| CREATE | `src/modules/todo/use_cases/create.py` | Create use case |
| CREATE | `src/modules/todo/use_cases/get_by_id.py` | Get by id use case |
| CREATE | `src/modules/todo/use_cases/update.py` | Update use case |
| CREATE | `src/modules/todo/use_cases/delete.py` | Delete use case |
| CREATE | `src/modules/todo/container.py` | DI container |
| CREATE | `src/modules/todo/router.py` | Flask Blueprint + 5 routes |
| CREATE | `tests/__init__.py` | Package marker |
| CREATE | `tests/conftest.py` | Shared fixtures (app, client) |
| CREATE | `tests/modules/todo/domain/test_todo.py` | Domain model tests |
| CREATE | `tests/modules/todo/infrastructure/test_todo_repository.py` | Repository tests |
| CREATE | `tests/modules/todo/serializers/test_todo_serializer.py` | Serializer tests |
| CREATE | `tests/modules/todo/use_cases/test_list.py` | List use case tests |
| CREATE | `tests/modules/todo/use_cases/test_create.py` | Create use case tests |
| CREATE | `tests/modules/todo/use_cases/test_get_by_id.py` | Get by id use case tests |
| CREATE | `tests/modules/todo/use_cases/test_update.py` | Update use case tests |
| CREATE | `tests/modules/todo/use_cases/test_delete.py` | Delete use case tests |
| CREATE | `tests/test_api.py` | HTTP integration tests |

---

## Task 1: Project Setup

**Files:**
- Modify: `requirements.txt`
- Create: `tests/__init__.py`, `tests/conftest.py`, and all nested `__init__.py` files
- Modify: `app.py`
- Modify: `src/core/extensions/db.py`

- [ ] **Step 1: Add pytest to requirements.txt**

```
flask==3.0.3
tinydb==4.8.0
dependency-injector==4.41.0
pytest==8.3.2
```

- [ ] **Step 2: Install dependencies**

```bash
pip install -r requirements.txt
```

Expected: all packages install without error.

- [ ] **Step 3: Create test package skeleton**

```bash
mkdir -p tests/modules/todo/domain \
         tests/modules/todo/infrastructure \
         tests/modules/todo/serializers \
         tests/modules/todo/use_cases

touch tests/__init__.py \
      tests/modules/__init__.py \
      tests/modules/todo/__init__.py \
      tests/modules/todo/domain/__init__.py \
      tests/modules/todo/infrastructure/__init__.py \
      tests/modules/todo/serializers/__init__.py \
      tests/modules/todo/use_cases/__init__.py
```

- [ ] **Step 4: Create `tests/conftest.py`**

```python
import pytest
from tinydb import TinyDB
from tinydb.storages import MemoryStorage
from app import create_app


@pytest.fixture
def app():
    return create_app(test_config={"db": TinyDB(storage=MemoryStorage)})


@pytest.fixture
def client(app):
    with app.test_client() as c:
        yield c
```

- [ ] **Step 5: Update `app.py` to accept `test_config`**

```python
from flask import Flask

from src.core.extensions import register_extensions


def create_app(test_config=None):
    app = Flask(__name__)

    if test_config:
        app.config.update(test_config)

    register_extensions(app)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(port=8000)
```

- [ ] **Step 6: Update `src/core/extensions/db.py` to skip if db already in config**

```python
from tinydb import TinyDB


def register_db(app):
    if "db" not in app.config:
        app.config["db"] = TinyDB("sbs.json")
    return app.config["db"]
```

- [ ] **Step 7: Verify pytest runs (nothing to collect yet)**

```bash
pytest tests/ -v
```

Expected: `no tests ran` or empty collection — no errors.

- [ ] **Step 8: Commit**

```bash
git add requirements.txt app.py src/core/extensions/db.py tests/
git commit -m "chore: add pytest and test skeleton"
```

---

## Task 2: Todo Domain Model

**Files:**
- Modify: `src/modules/todo/domain/todo.py`
- Create: `tests/modules/todo/domain/test_todo.py`

- [ ] **Step 1: Write failing tests**

`tests/modules/todo/domain/test_todo.py`:
```python
from src.modules.todo.domain.todo import Todo


def test_todo_stores_all_fields():
    todo = Todo(title="Buy milk", description="From the store", status="pending", id=1)
    assert todo.id == 1
    assert todo.title == "Buy milk"
    assert todo.description == "From the store"
    assert todo.status == "pending"


def test_todo_id_defaults_to_none():
    todo = Todo(title="Buy milk", description="From the store", status="pending")
    assert todo.id is None
```

- [ ] **Step 2: Run to verify failure**

```bash
pytest tests/modules/todo/domain/test_todo.py -v
```

Expected: FAIL — `__init__() got an unexpected keyword argument 'id'`

- [ ] **Step 3: Update `src/modules/todo/domain/todo.py`**

```python
class Todo:
    def __init__(self, title, description, status, id=None):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/modules/todo/domain/test_todo.py -v
```

Expected: 2 PASSED

- [ ] **Step 5: Commit**

```bash
git add src/modules/todo/domain/todo.py tests/modules/todo/domain/test_todo.py
git commit -m "feat: extend Todo entity with id field"
```

---

## Task 3: TinyDB Repository

**Files:**
- Create: `src/modules/todo/infrastructure/__init__.py`
- Create: `src/modules/todo/infrastructure/todo_repository.py`
- Create: `tests/modules/todo/infrastructure/test_todo_repository.py`

- [ ] **Step 1: Write failing tests**

`tests/modules/todo/infrastructure/test_todo_repository.py`:
```python
import pytest
from tinydb import TinyDB
from tinydb.storages import MemoryStorage

from src.modules.todo.infrastructure.todo_repository import TodoRepository


@pytest.fixture
def repo():
    db = TinyDB(storage=MemoryStorage)
    return TodoRepository(db)


def test_create_returns_todo_with_id(repo):
    todo = repo.create("Buy milk", "From the store", "pending")
    assert todo.id is not None
    assert todo.title == "Buy milk"
    assert todo.description == "From the store"
    assert todo.status == "pending"


def test_list_returns_all_todos(repo):
    repo.create("T1", "D1", "pending")
    repo.create("T2", "D2", "done")
    result = repo.list()
    assert len(result) == 2


def test_list_returns_empty_when_no_todos(repo):
    assert repo.list() == []


def test_get_returns_todo_by_id(repo):
    created = repo.create("T1", "D1", "pending")
    found = repo.get(created.id)
    assert found.title == "T1"
    assert found.id == created.id


def test_get_returns_none_for_missing_id(repo):
    assert repo.get(9999) is None


def test_update_changes_fields(repo):
    created = repo.create("T1", "D1", "pending")
    updated = repo.update(created.id, {"status": "done"})
    assert updated.status == "done"
    assert updated.title == "T1"


def test_update_returns_none_for_missing_id(repo):
    assert repo.update(9999, {"status": "done"}) is None


def test_delete_removes_todo(repo):
    created = repo.create("T1", "D1", "pending")
    result = repo.delete(created.id)
    assert result is True
    assert repo.get(created.id) is None


def test_delete_returns_false_for_missing_id(repo):
    assert repo.delete(9999) is False
```

- [ ] **Step 2: Run to verify failure**

```bash
pytest tests/modules/todo/infrastructure/test_todo_repository.py -v
```

Expected: FAIL — `ModuleNotFoundError: No module named 'src.modules.todo.infrastructure.todo_repository'`

- [ ] **Step 3: Create `src/modules/todo/infrastructure/__init__.py`** (empty file)

- [ ] **Step 4: Create `src/modules/todo/infrastructure/todo_repository.py`**

```python
from src.modules.todo.domain.todo import Todo


class TodoRepository:
    def __init__(self, db):
        self.table = db.table("todos")

    def list(self):
        return [self._to_entity(doc) for doc in self.table.all()]

    def get(self, id):
        doc = self.table.get(doc_id=id)
        return self._to_entity(doc) if doc else None

    def create(self, title, description, status):
        doc_id = self.table.insert({"title": title, "description": description, "status": status})
        return Todo(id=doc_id, title=title, description=description, status=status)

    def update(self, id, data):
        if self.table.get(doc_id=id) is None:
            return None
        self.table.update(data, doc_ids=[id])
        return self.get(id)

    def delete(self, id):
        if self.table.get(doc_id=id) is None:
            return False
        self.table.remove(doc_ids=[id])
        return True

    def _to_entity(self, doc):
        return Todo(
            id=doc.doc_id,
            title=doc["title"],
            description=doc["description"],
            status=doc["status"],
        )
```

- [ ] **Step 5: Run tests to verify they pass**

```bash
pytest tests/modules/todo/infrastructure/test_todo_repository.py -v
```

Expected: 9 PASSED

- [ ] **Step 6: Commit**

```bash
git add src/modules/todo/infrastructure/ tests/modules/todo/infrastructure/
git commit -m "feat: add TinyDB todo repository"
```

---

## Task 4: Serializer

**Files:**
- Create: `src/modules/todo/serializers/__init__.py`
- Create: `src/modules/todo/serializers/todo_serializer.py`
- Create: `tests/modules/todo/serializers/test_todo_serializer.py`

- [ ] **Step 1: Write failing tests**

`tests/modules/todo/serializers/test_todo_serializer.py`:
```python
from src.modules.todo.domain.todo import Todo
from src.modules.todo.serializers.todo_serializer import TodoSerializer


def test_serialize_returns_dict():
    todo = Todo(id=1, title="Buy milk", description="From the store", status="pending")
    result = TodoSerializer().serialize(todo)
    assert result == {
        "id": 1,
        "title": "Buy milk",
        "description": "From the store",
        "status": "pending",
    }


def test_serialize_many_returns_list_of_dicts():
    todos = [
        Todo(id=1, title="T1", description="D1", status="pending"),
        Todo(id=2, title="T2", description="D2", status="done"),
    ]
    result = TodoSerializer().serialize_many(todos)
    assert len(result) == 2
    assert result[0]["id"] == 1
    assert result[1]["id"] == 2


def test_serialize_many_returns_empty_list_for_no_todos():
    assert TodoSerializer().serialize_many([]) == []
```

- [ ] **Step 2: Run to verify failure**

```bash
pytest tests/modules/todo/serializers/test_todo_serializer.py -v
```

Expected: FAIL — `ModuleNotFoundError`

- [ ] **Step 3: Create `src/modules/todo/serializers/__init__.py`** (empty file)

- [ ] **Step 4: Create `src/modules/todo/serializers/todo_serializer.py`**

```python
class TodoSerializer:
    def serialize(self, todo):
        return {
            "id": todo.id,
            "title": todo.title,
            "description": todo.description,
            "status": todo.status,
        }

    def serialize_many(self, todos):
        return [self.serialize(todo) for todo in todos]
```

- [ ] **Step 5: Run tests to verify they pass**

```bash
pytest tests/modules/todo/serializers/test_todo_serializer.py -v
```

Expected: 3 PASSED

- [ ] **Step 6: Commit**

```bash
git add src/modules/todo/serializers/ tests/modules/todo/serializers/
git commit -m "feat: add todo serializer"
```

---

## Task 5: List Use Case (fix existing bug)

**Files:**
- Modify: `src/modules/todo/use_cases/list.py`
- Create: `tests/modules/todo/use_cases/test_list.py`

- [ ] **Step 1: Write failing tests**

`tests/modules/todo/use_cases/test_list.py`:
```python
from unittest.mock import MagicMock

from src.modules.todo.use_cases.list import ListTodoUseCase


def test_execute_returns_serialized_todos():
    repo = MagicMock()
    serializer = MagicMock()
    todos = [MagicMock(), MagicMock()]
    repo.list.return_value = todos
    serializer.serialize_many.return_value = [{"id": 1}, {"id": 2}]

    result = ListTodoUseCase(repo, serializer).execute()

    repo.list.assert_called_once()
    serializer.serialize_many.assert_called_once_with(todos)
    assert result == [{"id": 1}, {"id": 2}]


def test_execute_returns_empty_list_when_no_todos():
    repo = MagicMock()
    serializer = MagicMock()
    repo.list.return_value = []
    serializer.serialize_many.return_value = []

    result = ListTodoUseCase(repo, serializer).execute()

    assert result == []
```

- [ ] **Step 2: Run to verify failure**

```bash
pytest tests/modules/todo/use_cases/test_list.py -v
```

Expected: FAIL — serializer mock's `serialize_many` is never called (bug: constructor assigns `todo_repository` to `self.todo_serializer`).

- [ ] **Step 3: Fix `src/modules/todo/use_cases/list.py`**

```python
class ListTodoUseCase:
    def __init__(self, todo_repository, todo_serializer):
        self.todo_repository = todo_repository
        self.todo_serializer = todo_serializer

    def execute(self):
        todos = self.todo_repository.list()
        return self.todo_serializer.serialize_many(todos)
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/modules/todo/use_cases/test_list.py -v
```

Expected: 2 PASSED

- [ ] **Step 5: Commit**

```bash
git add src/modules/todo/use_cases/list.py tests/modules/todo/use_cases/test_list.py
git commit -m "fix: correct todo_serializer assignment in ListTodoUseCase"
```

---

## Task 6: Create Use Case

**Files:**
- Create: `src/modules/todo/use_cases/create.py`
- Create: `tests/modules/todo/use_cases/test_create.py`

- [ ] **Step 1: Write failing tests**

`tests/modules/todo/use_cases/test_create.py`:
```python
from unittest.mock import MagicMock

from src.modules.todo.use_cases.create import CreateTodoUseCase


def test_execute_creates_and_returns_serialized_todo():
    repo = MagicMock()
    serializer = MagicMock()
    todo = MagicMock()
    repo.create.return_value = todo
    serializer.serialize.return_value = {"id": 1, "title": "Buy milk", "status": "pending"}

    result = CreateTodoUseCase(repo, serializer).execute("Buy milk", "From the store", "pending")

    repo.create.assert_called_once_with("Buy milk", "From the store", "pending")
    serializer.serialize.assert_called_once_with(todo)
    assert result == {"id": 1, "title": "Buy milk", "status": "pending"}
```

- [ ] **Step 2: Run to verify failure**

```bash
pytest tests/modules/todo/use_cases/test_create.py -v
```

Expected: FAIL — `ModuleNotFoundError`

- [ ] **Step 3: Create `src/modules/todo/use_cases/create.py`**

```python
class CreateTodoUseCase:
    def __init__(self, todo_repository, todo_serializer):
        self.todo_repository = todo_repository
        self.todo_serializer = todo_serializer

    def execute(self, title, description, status):
        todo = self.todo_repository.create(title, description, status)
        return self.todo_serializer.serialize(todo)
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/modules/todo/use_cases/test_create.py -v
```

Expected: 1 PASSED

- [ ] **Step 5: Commit**

```bash
git add src/modules/todo/use_cases/create.py tests/modules/todo/use_cases/test_create.py
git commit -m "feat: add CreateTodoUseCase"
```

---

## Task 7: Get By ID Use Case

**Files:**
- Create: `src/modules/todo/use_cases/get_by_id.py`
- Create: `tests/modules/todo/use_cases/test_get_by_id.py`

- [ ] **Step 1: Write failing tests**

`tests/modules/todo/use_cases/test_get_by_id.py`:
```python
import pytest
from unittest.mock import MagicMock
from werkzeug.exceptions import NotFound

from src.modules.todo.use_cases.get_by_id import GetTodoByIdUseCase


def test_execute_returns_serialized_todo():
    repo = MagicMock()
    serializer = MagicMock()
    todo = MagicMock()
    repo.get.return_value = todo
    serializer.serialize.return_value = {"id": 1, "title": "Buy milk"}

    result = GetTodoByIdUseCase(repo, serializer).execute(1)

    repo.get.assert_called_once_with(1)
    serializer.serialize.assert_called_once_with(todo)
    assert result == {"id": 1, "title": "Buy milk"}


def test_execute_raises_404_when_not_found():
    repo = MagicMock()
    serializer = MagicMock()
    repo.get.return_value = None

    with pytest.raises(NotFound):
        GetTodoByIdUseCase(repo, serializer).execute(999)
```

- [ ] **Step 2: Run to verify failure**

```bash
pytest tests/modules/todo/use_cases/test_get_by_id.py -v
```

Expected: FAIL — `ModuleNotFoundError`

- [ ] **Step 3: Create `src/modules/todo/use_cases/get_by_id.py`**

```python
from flask import abort


class GetTodoByIdUseCase:
    def __init__(self, todo_repository, todo_serializer):
        self.todo_repository = todo_repository
        self.todo_serializer = todo_serializer

    def execute(self, id):
        todo = self.todo_repository.get(id)
        if todo is None:
            abort(404)
        return self.todo_serializer.serialize(todo)
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/modules/todo/use_cases/test_get_by_id.py -v
```

Expected: 2 PASSED

- [ ] **Step 5: Commit**

```bash
git add src/modules/todo/use_cases/get_by_id.py tests/modules/todo/use_cases/test_get_by_id.py
git commit -m "feat: add GetTodoByIdUseCase"
```

---

## Task 8: Update Use Case

**Files:**
- Create: `src/modules/todo/use_cases/update.py`
- Create: `tests/modules/todo/use_cases/test_update.py`

- [ ] **Step 1: Write failing tests**

`tests/modules/todo/use_cases/test_update.py`:
```python
import pytest
from unittest.mock import MagicMock
from werkzeug.exceptions import NotFound

from src.modules.todo.use_cases.update import UpdateTodoUseCase


def test_execute_updates_and_returns_serialized_todo():
    repo = MagicMock()
    serializer = MagicMock()
    todo = MagicMock()
    repo.update.return_value = todo
    serializer.serialize.return_value = {"id": 1, "status": "done"}

    result = UpdateTodoUseCase(repo, serializer).execute(1, {"status": "done"})

    repo.update.assert_called_once_with(1, {"status": "done"})
    serializer.serialize.assert_called_once_with(todo)
    assert result == {"id": 1, "status": "done"}


def test_execute_raises_404_when_not_found():
    repo = MagicMock()
    serializer = MagicMock()
    repo.update.return_value = None

    with pytest.raises(NotFound):
        UpdateTodoUseCase(repo, serializer).execute(999, {"status": "done"})
```

- [ ] **Step 2: Run to verify failure**

```bash
pytest tests/modules/todo/use_cases/test_update.py -v
```

Expected: FAIL — `ModuleNotFoundError`

- [ ] **Step 3: Create `src/modules/todo/use_cases/update.py`**

```python
from flask import abort


class UpdateTodoUseCase:
    def __init__(self, todo_repository, todo_serializer):
        self.todo_repository = todo_repository
        self.todo_serializer = todo_serializer

    def execute(self, id, data):
        todo = self.todo_repository.update(id, data)
        if todo is None:
            abort(404)
        return self.todo_serializer.serialize(todo)
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/modules/todo/use_cases/test_update.py -v
```

Expected: 2 PASSED

- [ ] **Step 5: Commit**

```bash
git add src/modules/todo/use_cases/update.py tests/modules/todo/use_cases/test_update.py
git commit -m "feat: add UpdateTodoUseCase"
```

---

## Task 9: Delete Use Case

**Files:**
- Create: `src/modules/todo/use_cases/delete.py`
- Create: `tests/modules/todo/use_cases/test_delete.py`

- [ ] **Step 1: Write failing tests**

`tests/modules/todo/use_cases/test_delete.py`:
```python
import pytest
from unittest.mock import MagicMock
from werkzeug.exceptions import NotFound

from src.modules.todo.use_cases.delete import DeleteTodoUseCase


def test_execute_deletes_todo():
    repo = MagicMock()
    repo.delete.return_value = True

    DeleteTodoUseCase(repo).execute(1)

    repo.delete.assert_called_once_with(1)


def test_execute_raises_404_when_not_found():
    repo = MagicMock()
    repo.delete.return_value = False

    with pytest.raises(NotFound):
        DeleteTodoUseCase(repo).execute(999)
```

- [ ] **Step 2: Run to verify failure**

```bash
pytest tests/modules/todo/use_cases/test_delete.py -v
```

Expected: FAIL — `ModuleNotFoundError`

- [ ] **Step 3: Create `src/modules/todo/use_cases/delete.py`**

```python
from flask import abort


class DeleteTodoUseCase:
    def __init__(self, todo_repository):
        self.todo_repository = todo_repository

    def execute(self, id):
        deleted = self.todo_repository.delete(id)
        if not deleted:
            abort(404)
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/modules/todo/use_cases/test_delete.py -v
```

Expected: 2 PASSED

- [ ] **Step 5: Commit**

```bash
git add src/modules/todo/use_cases/delete.py tests/modules/todo/use_cases/test_delete.py
git commit -m "feat: add DeleteTodoUseCase"
```

---

## Task 10: Container

**Files:**
- Create: `src/modules/todo/container.py`

- [ ] **Step 1: Create `src/modules/todo/container.py`**

```python
from dependency_injector import containers, providers

from src.modules.todo.infrastructure.todo_repository import TodoRepository
from src.modules.todo.serializers.todo_serializer import TodoSerializer
from src.modules.todo.use_cases.list import ListTodoUseCase
from src.modules.todo.use_cases.create import CreateTodoUseCase
from src.modules.todo.use_cases.get_by_id import GetTodoByIdUseCase
from src.modules.todo.use_cases.update import UpdateTodoUseCase
from src.modules.todo.use_cases.delete import DeleteTodoUseCase


class TodoContainer(containers.DeclarativeContainer):
    db = providers.Object(None)

    todo_repository = providers.Factory(TodoRepository, db=db)
    todo_serializer = providers.Singleton(TodoSerializer)

    list_todo_use_case = providers.Factory(
        ListTodoUseCase,
        todo_repository=todo_repository,
        todo_serializer=todo_serializer,
    )
    create_todo_use_case = providers.Factory(
        CreateTodoUseCase,
        todo_repository=todo_repository,
        todo_serializer=todo_serializer,
    )
    get_todo_by_id_use_case = providers.Factory(
        GetTodoByIdUseCase,
        todo_repository=todo_repository,
        todo_serializer=todo_serializer,
    )
    update_todo_use_case = providers.Factory(
        UpdateTodoUseCase,
        todo_repository=todo_repository,
        todo_serializer=todo_serializer,
    )
    delete_todo_use_case = providers.Factory(
        DeleteTodoUseCase,
        todo_repository=todo_repository,
    )
```

- [ ] **Step 2: Verify the container wires up correctly**

```bash
python -c "
from tinydb import TinyDB
from tinydb.storages import MemoryStorage
from dependency_injector import providers
from src.modules.todo.container import TodoContainer

db = TinyDB(storage=MemoryStorage)
c = TodoContainer()
c.db.override(providers.Object(db))

uc = c.list_todo_use_case()
print('Container OK:', uc)
"
```

Expected: prints `Container OK: <ListTodoUseCase object ...>` without errors.

- [ ] **Step 3: Commit**

```bash
git add src/modules/todo/container.py
git commit -m "feat: add TodoContainer with dependency injection wiring"
```

---

## Task 11: Router, Wiring, and Integration Tests

**Files:**
- Create: `src/modules/todo/router.py`
- Modify: `src/core/extensions/routes.py`
- Create: `tests/test_api.py`

- [ ] **Step 1: Write failing integration tests**

`tests/test_api.py`:
```python
import pytest


def test_create_todo_returns_201(client):
    response = client.post("/todos/", json={
        "title": "Buy milk",
        "description": "From the store",
        "status": "pending",
    })
    assert response.status_code == 201
    data = response.get_json()
    assert data["id"] is not None
    assert data["title"] == "Buy milk"
    assert data["status"] == "pending"


def test_create_todo_returns_400_when_title_missing(client):
    response = client.post("/todos/", json={"description": "D1", "status": "pending"})
    assert response.status_code == 400
    assert "error" in response.get_json()


def test_create_todo_returns_400_for_invalid_status(client):
    response = client.post("/todos/", json={
        "title": "T1",
        "description": "D1",
        "status": "invalid",
    })
    assert response.status_code == 400


def test_list_todos_returns_200(client):
    client.post("/todos/", json={"title": "T1", "description": "D1", "status": "pending"})
    client.post("/todos/", json={"title": "T2", "description": "D2", "status": "done"})
    response = client.get("/todos/")
    assert response.status_code == 200
    assert len(response.get_json()) == 2


def test_list_todos_returns_empty_list(client):
    response = client.get("/todos/")
    assert response.status_code == 200
    assert response.get_json() == []


def test_get_todo_returns_200(client):
    created = client.post("/todos/", json={
        "title": "Buy milk",
        "description": "From the store",
        "status": "pending",
    }).get_json()
    response = client.get(f"/todos/{created['id']}")
    assert response.status_code == 200
    assert response.get_json()["title"] == "Buy milk"


def test_get_todo_returns_404_for_missing(client):
    response = client.get("/todos/9999")
    assert response.status_code == 404


def test_update_todo_returns_200(client):
    created = client.post("/todos/", json={
        "title": "Buy milk",
        "description": "From the store",
        "status": "pending",
    }).get_json()
    response = client.put(f"/todos/{created['id']}", json={"status": "done"})
    assert response.status_code == 200
    assert response.get_json()["status"] == "done"


def test_update_todo_returns_404_for_missing(client):
    response = client.put("/todos/9999", json={"status": "done"})
    assert response.status_code == 404


def test_update_todo_returns_400_for_invalid_status(client):
    created = client.post("/todos/", json={
        "title": "T1",
        "description": "D1",
        "status": "pending",
    }).get_json()
    response = client.put(f"/todos/{created['id']}", json={"status": "invalid"})
    assert response.status_code == 400


def test_delete_todo_returns_204(client):
    created = client.post("/todos/", json={
        "title": "Buy milk",
        "description": "From the store",
        "status": "pending",
    }).get_json()
    response = client.delete(f"/todos/{created['id']}")
    assert response.status_code == 204


def test_delete_todo_returns_404_for_missing(client):
    response = client.delete("/todos/9999")
    assert response.status_code == 404


def test_deleted_todo_no_longer_appears_in_list(client):
    created = client.post("/todos/", json={
        "title": "Buy milk",
        "description": "From the store",
        "status": "pending",
    }).get_json()
    client.delete(f"/todos/{created['id']}")
    todos = client.get("/todos/").get_json()
    assert all(t["id"] != created["id"] for t in todos)
```

- [ ] **Step 2: Run to verify failure**

```bash
pytest tests/test_api.py -v
```

Expected: FAIL — `404 NOT FOUND` on all `/todos/` routes (routes not registered yet).

- [ ] **Step 3: Create `src/modules/todo/router.py`**

```python
from flask import Blueprint, jsonify, request, current_app
from dependency_injector import providers

from src.modules.todo.container import TodoContainer


def register_todo_routes(app):
    todo_bp = Blueprint("todo_bp", __name__)

    def get_container():
        container = TodoContainer()
        container.db.override(providers.Object(current_app.config["db"]))
        return container

    @todo_bp.route("/", methods=["POST"])
    def create_todo():
        data = request.get_json() or {}
        title = data.get("title")
        description = data.get("description")
        status = data.get("status", "pending")
        if not title or not description:
            return jsonify({"error": "title and description are required"}), 400
        if status not in ("pending", "in_progress", "done"):
            return jsonify({"error": "status must be pending, in_progress, or done"}), 400
        result = get_container().create_todo_use_case().execute(title, description, status)
        return jsonify(result), 201

    @todo_bp.route("/", methods=["GET"])
    def list_todos():
        result = get_container().list_todo_use_case().execute()
        return jsonify(result), 200

    @todo_bp.route("/<int:id>", methods=["GET"])
    def get_todo(id):
        result = get_container().get_todo_by_id_use_case().execute(id)
        return jsonify(result), 200

    @todo_bp.route("/<int:id>", methods=["PUT"])
    def update_todo(id):
        data = request.get_json() or {}
        allowed = {"title", "description", "status"}
        update_data = {k: v for k, v in data.items() if k in allowed}
        if "status" in update_data and update_data["status"] not in ("pending", "in_progress", "done"):
            return jsonify({"error": "status must be pending, in_progress, or done"}), 400
        result = get_container().update_todo_use_case().execute(id, update_data)
        return jsonify(result), 200

    @todo_bp.route("/<int:id>", methods=["DELETE"])
    def delete_todo(id):
        get_container().delete_todo_use_case().execute(id)
        return "", 204

    app.register_blueprint(todo_bp, url_prefix="/todos")
```

- [ ] **Step 4: Update `src/core/extensions/routes.py`**

```python
def register_routes(app):
    from src.modules.health.router import register_health_routes
    from src.modules.todo.router import register_todo_routes

    register_health_routes(app)
    register_todo_routes(app)

    return app
```

- [ ] **Step 5: Run integration tests**

```bash
pytest tests/test_api.py -v
```

Expected: all 13 tests PASSED.

- [ ] **Step 6: Run the full test suite**

```bash
pytest tests/ -v
```

Expected: all tests PASSED with no errors.

- [ ] **Step 7: Commit**

```bash
git add src/modules/todo/router.py src/core/extensions/routes.py tests/test_api.py
git commit -m "feat: wire todo router into Flask app and add integration tests"
```

---

## Done

All tests passing means:

- `GET /todos/` returns an empty list on a fresh db
- `POST /todos/` creates a todo and returns it with an `id`
- `GET /todos/<id>` retrieves it; unknown id → 404
- `PUT /todos/<id>` updates fields; unknown id → 404; invalid status → 400
- `DELETE /todos/<id>` removes it and returns 204; unknown id → 404
