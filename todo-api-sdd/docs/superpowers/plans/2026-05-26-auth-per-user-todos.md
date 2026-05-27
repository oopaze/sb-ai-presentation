# Auth + Per-User Todos Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add JWT authentication and per-user todo isolation so every todo operation is scoped to the authenticated user.

**Architecture:** New `src/modules/auth/` module (User entity, UserRepository, RegisterUseCase, LoginUseCase) mirrors the existing `todo` module structure. Shared JWT infrastructure lives in `src/core/auth/` (jwt_service + @require_auth guard). All todo routes require a valid Bearer token; the repository filters every query by `user_id`.

**Tech Stack:** Flask, TinyDB, dependency-injector, PyJWT, bcrypt, pytest

---

## File Map

**New files:**
- `src/core/auth/__init__.py`
- `src/core/auth/jwt_service.py` — `create_token(user_id)` / `decode_token(token)`
- `src/core/auth/jwt_guard.py` — `@require_auth` decorator, sets `g.user_id`
- `src/modules/auth/__init__.py`
- `src/modules/auth/domain/__init__.py`
- `src/modules/auth/domain/user.py` — `User(email, password_hash, id=None)`
- `src/modules/auth/infrastructure/__init__.py`
- `src/modules/auth/infrastructure/user_repository.py` — `find_by_email`, `create`
- `src/modules/auth/use_cases/__init__.py`
- `src/modules/auth/use_cases/register.py` — `RegisterUseCase`
- `src/modules/auth/use_cases/login.py` — `LoginUseCase`
- `src/modules/auth/serializers/__init__.py`
- `src/modules/auth/serializers/user_serializer.py` — `{id, email}`
- `src/modules/auth/container.py` — `AuthContainer`
- `src/modules/auth/router.py` — `POST /auth/register`, `POST /auth/login`
- `tests/core/__init__.py`
- `tests/core/auth/__init__.py`
- `tests/core/auth/test_jwt_service.py`
- `tests/core/auth/test_jwt_guard.py`
- `tests/modules/auth/__init__.py`
- `tests/modules/auth/domain/__init__.py`
- `tests/modules/auth/domain/test_user.py`
- `tests/modules/auth/infrastructure/__init__.py`
- `tests/modules/auth/infrastructure/test_user_repository.py`
- `tests/modules/auth/use_cases/__init__.py`
- `tests/modules/auth/use_cases/test_register.py`
- `tests/modules/auth/use_cases/test_login.py`
- `tests/modules/auth/serializers/__init__.py`
- `tests/modules/auth/serializers/test_user_serializer.py`

**Modified files:**
- `requirements.txt` — add PyJWT, bcrypt
- `src/core/extensions/routes.py` — register auth blueprint
- `src/modules/todo/domain/todo.py` — add `user_id` field
- `src/modules/todo/infrastructure/todo_repository.py` — all methods take `user_id`
- `src/modules/todo/use_cases/create.py` — `execute(..., user_id)`
- `src/modules/todo/use_cases/list.py` — `execute(user_id)`
- `src/modules/todo/use_cases/get_by_id.py` — `execute(id, user_id)`
- `src/modules/todo/use_cases/update.py` — `execute(id, user_id, data)`
- `src/modules/todo/use_cases/delete.py` — `execute(id, user_id)`
- `src/modules/todo/router.py` — `@require_auth` on all routes, pass `g.user_id`
- `tests/modules/todo/domain/test_todo.py`
- `tests/modules/todo/infrastructure/test_todo_repository.py`
- `tests/modules/todo/use_cases/test_create.py`
- `tests/modules/todo/use_cases/test_list.py`
- `tests/modules/todo/use_cases/test_get_by_id.py`
- `tests/modules/todo/use_cases/test_update.py`
- `tests/modules/todo/use_cases/test_delete.py`
- `tests/test_api.py`

---

### Task 1: Install dependencies

**Files:**
- Modify: `requirements.txt`

- [ ] **Step 1: Add PyJWT and bcrypt to requirements.txt**

Replace the contents of `requirements.txt` with:
```
flask==3.0.3
tinydb==4.8.0
dependency-injector==4.41.0
pytest==8.3.2
PyJWT==2.9.0
bcrypt==4.2.0
```

- [ ] **Step 2: Install dependencies**

```bash
pip install PyJWT==2.9.0 bcrypt==4.2.0
```

Expected: packages install without errors.

- [ ] **Step 3: Verify installation**

```bash
python -c "import jwt; import bcrypt; print('ok')"
```

Expected: `ok`

- [ ] **Step 4: Commit**

```bash
git add requirements.txt
git commit -m "chore: add PyJWT and bcrypt dependencies"
```

---

### Task 2: JWT service

**Files:**
- Create: `src/core/auth/__init__.py`
- Create: `src/core/auth/jwt_service.py`
- Create: `tests/core/__init__.py`
- Create: `tests/core/auth/__init__.py`
- Create: `tests/core/auth/test_jwt_service.py`

- [ ] **Step 1: Write the failing tests**

Create `tests/core/__init__.py` and `tests/core/auth/__init__.py` (both empty).

Create `tests/core/auth/test_jwt_service.py`:
```python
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
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest tests/core/auth/test_jwt_service.py -v
```

Expected: `ModuleNotFoundError: No module named 'src.core.auth.jwt_service'`

- [ ] **Step 3: Create the module**

Create `src/core/auth/__init__.py` (empty).

Create `src/core/auth/jwt_service.py`:
```python
import jwt
from datetime import datetime, timedelta, timezone

SECRET_KEY = "dev-secret-key"
ALGORITHM = "HS256"


def create_token(user_id: int) -> str:
    payload = {
        "user_id": user_id,
        "exp": datetime.now(timezone.utc) + timedelta(hours=24),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_token(token: str) -> dict:
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/core/auth/test_jwt_service.py -v
```

Expected: 4 tests PASSED.

- [ ] **Step 5: Commit**

```bash
git add src/core/auth/ tests/core/
git commit -m "feat: add JWT service"
```

---

### Task 3: @require_auth guard

**Files:**
- Create: `src/core/auth/jwt_guard.py`
- Create: `tests/core/auth/test_jwt_guard.py`

- [ ] **Step 1: Write the failing tests**

Create `tests/core/auth/test_jwt_guard.py`:
```python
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
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest tests/core/auth/test_jwt_guard.py -v
```

Expected: `ModuleNotFoundError: No module named 'src.core.auth.jwt_guard'`

- [ ] **Step 3: Implement the guard**

Create `src/core/auth/jwt_guard.py`:
```python
from functools import wraps
import jwt
from flask import request, jsonify, g
from src.core.auth import jwt_service


def require_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return jsonify({"error": "missing or invalid Authorization header"}), 401
        token = auth_header[len("Bearer "):]
        try:
            payload = jwt_service.decode_token(token)
        except jwt.InvalidTokenError:
            return jsonify({"error": "invalid or expired token"}), 401
        g.user_id = payload["user_id"]
        return f(*args, **kwargs)
    return decorated
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/core/auth/test_jwt_guard.py -v
```

Expected: 4 tests PASSED.

- [ ] **Step 5: Commit**

```bash
git add src/core/auth/jwt_guard.py tests/core/auth/test_jwt_guard.py
git commit -m "feat: add @require_auth JWT guard"
```

---

### Task 4: User domain entity

**Files:**
- Create: `src/modules/auth/__init__.py`
- Create: `src/modules/auth/domain/__init__.py`
- Create: `src/modules/auth/domain/user.py`
- Create: `tests/modules/auth/__init__.py`
- Create: `tests/modules/auth/domain/__init__.py`
- Create: `tests/modules/auth/domain/test_user.py`

- [ ] **Step 1: Write the failing tests**

Create all `__init__.py` files listed above (all empty).

Create `tests/modules/auth/domain/test_user.py`:
```python
from src.modules.auth.domain.user import User


def test_user_stores_fields():
    user = User(email="a@b.com", password_hash="hash123", id=1)
    assert user.id == 1
    assert user.email == "a@b.com"
    assert user.password_hash == "hash123"


def test_user_id_defaults_to_none():
    user = User(email="a@b.com", password_hash="hash")
    assert user.id is None
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest tests/modules/auth/domain/test_user.py -v
```

Expected: `ModuleNotFoundError: No module named 'src.modules.auth.domain.user'`

- [ ] **Step 3: Implement**

Create `src/modules/auth/domain/user.py`:
```python
class User:
    def __init__(self, email, password_hash, id=None):
        self.id = id
        self.email = email
        self.password_hash = password_hash
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/modules/auth/domain/test_user.py -v
```

Expected: 2 tests PASSED.

- [ ] **Step 5: Commit**

```bash
git add src/modules/auth/ tests/modules/auth/
git commit -m "feat: add User domain entity"
```

---

### Task 5: UserRepository

**Files:**
- Create: `src/modules/auth/infrastructure/__init__.py`
- Create: `src/modules/auth/infrastructure/user_repository.py`
- Create: `tests/modules/auth/infrastructure/__init__.py`
- Create: `tests/modules/auth/infrastructure/test_user_repository.py`

- [ ] **Step 1: Write the failing tests**

Create `__init__.py` files (empty). Create `tests/modules/auth/infrastructure/test_user_repository.py`:
```python
import pytest
from tinydb import TinyDB
from tinydb.storages import MemoryStorage
from src.modules.auth.infrastructure.user_repository import UserRepository


@pytest.fixture
def repo():
    db = TinyDB(storage=MemoryStorage)
    return UserRepository(db)


def test_create_returns_user_with_id(repo):
    user = repo.create("a@b.com", "hash123")
    assert user.id is not None
    assert user.email == "a@b.com"
    assert user.password_hash == "hash123"


def test_find_by_email_returns_user(repo):
    repo.create("a@b.com", "hash123")
    user = repo.find_by_email("a@b.com")
    assert user is not None
    assert user.email == "a@b.com"


def test_find_by_email_returns_none_for_unknown(repo):
    assert repo.find_by_email("x@y.com") is None


def test_find_by_email_returns_first_match(repo):
    repo.create("a@b.com", "hash1")
    user = repo.find_by_email("a@b.com")
    assert user.password_hash == "hash1"
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest tests/modules/auth/infrastructure/test_user_repository.py -v
```

Expected: `ModuleNotFoundError: No module named 'src.modules.auth.infrastructure.user_repository'`

- [ ] **Step 3: Implement**

Create `src/modules/auth/infrastructure/user_repository.py`:
```python
from tinydb import Query
from src.modules.auth.domain.user import User


class UserRepository:
    def __init__(self, db):
        self.table = db.table("users")

    def find_by_email(self, email):
        UserQuery = Query()
        doc = self.table.get(UserQuery.email == email)
        return self._to_entity(doc) if doc else None

    def create(self, email, password_hash):
        doc_id = self.table.insert({"email": email, "password_hash": password_hash})
        return User(id=doc_id, email=email, password_hash=password_hash)

    def _to_entity(self, doc):
        return User(id=doc.doc_id, email=doc["email"], password_hash=doc["password_hash"])
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/modules/auth/infrastructure/test_user_repository.py -v
```

Expected: 4 tests PASSED.

- [ ] **Step 5: Commit**

```bash
git add src/modules/auth/infrastructure/ tests/modules/auth/infrastructure/
git commit -m "feat: add UserRepository"
```

---

### Task 6: RegisterUseCase

**Files:**
- Create: `src/modules/auth/use_cases/__init__.py`
- Create: `src/modules/auth/use_cases/register.py`
- Create: `src/modules/auth/serializers/__init__.py`
- Create: `src/modules/auth/serializers/user_serializer.py`
- Create: `tests/modules/auth/use_cases/__init__.py`
- Create: `tests/modules/auth/use_cases/test_register.py`
- Create: `tests/modules/auth/serializers/__init__.py`
- Create: `tests/modules/auth/serializers/test_user_serializer.py`

- [ ] **Step 1: Write the failing tests**

Create all `__init__.py` files (empty).

Create `tests/modules/auth/serializers/test_user_serializer.py`:
```python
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
```

Create `tests/modules/auth/use_cases/test_register.py`:
```python
import pytest
import bcrypt
from unittest.mock import MagicMock
from werkzeug.exceptions import BadRequest
from flask import Flask
from src.modules.auth.use_cases.register import RegisterUseCase


@pytest.fixture
def app():
    return Flask(__name__)


def test_register_creates_user_and_returns_serialized(app):
    repo = MagicMock()
    serializer = MagicMock()
    repo.find_by_email.return_value = None
    repo.create.return_value = MagicMock()
    serializer.serialize.return_value = {"id": 1, "email": "a@b.com"}

    with app.app_context():
        result = RegisterUseCase(repo, serializer).execute("a@b.com", "secret")

    assert result == {"id": 1, "email": "a@b.com"}
    repo.create.assert_called_once()


def test_register_aborts_400_for_duplicate_email(app):
    repo = MagicMock()
    serializer = MagicMock()
    repo.find_by_email.return_value = MagicMock()

    with app.app_context():
        with pytest.raises(BadRequest):
            RegisterUseCase(repo, serializer).execute("a@b.com", "secret")

    repo.create.assert_not_called()


def test_register_stores_hashed_password(app):
    repo = MagicMock()
    serializer = MagicMock()
    repo.find_by_email.return_value = None
    repo.create.return_value = MagicMock()
    serializer.serialize.return_value = {}

    with app.app_context():
        RegisterUseCase(repo, serializer).execute("a@b.com", "mypassword")

    email, password_hash = repo.create.call_args[0]
    assert bcrypt.checkpw(b"mypassword", password_hash.encode())
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest tests/modules/auth/use_cases/test_register.py tests/modules/auth/serializers/test_user_serializer.py -v
```

Expected: `ModuleNotFoundError` for missing modules.

- [ ] **Step 3: Implement UserSerializer**

Create `src/modules/auth/serializers/user_serializer.py`:
```python
class UserSerializer:
    def serialize(self, user):
        return {"id": user.id, "email": user.email}
```

- [ ] **Step 4: Implement RegisterUseCase**

Create `src/modules/auth/use_cases/register.py`:
```python
import bcrypt
from flask import abort


class RegisterUseCase:
    def __init__(self, user_repository, user_serializer):
        self.user_repository = user_repository
        self.user_serializer = user_serializer

    def execute(self, email, password):
        if self.user_repository.find_by_email(email) is not None:
            abort(400, description="email already registered")
        password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        user = self.user_repository.create(email, password_hash)
        return self.user_serializer.serialize(user)
```

- [ ] **Step 5: Run tests to verify they pass**

```bash
pytest tests/modules/auth/use_cases/test_register.py tests/modules/auth/serializers/test_user_serializer.py -v
```

Expected: 5 tests PASSED.

- [ ] **Step 6: Commit**

```bash
git add src/modules/auth/use_cases/ src/modules/auth/serializers/ tests/modules/auth/use_cases/test_register.py tests/modules/auth/serializers/
git commit -m "feat: add RegisterUseCase and UserSerializer"
```

---

### Task 7: LoginUseCase

**Files:**
- Create: `src/modules/auth/use_cases/login.py`
- Create: `tests/modules/auth/use_cases/test_login.py`

- [ ] **Step 1: Write the failing tests**

Create `tests/modules/auth/use_cases/test_login.py`:
```python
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
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest tests/modules/auth/use_cases/test_login.py -v
```

Expected: `ModuleNotFoundError: No module named 'src.modules.auth.use_cases.login'`

- [ ] **Step 3: Implement**

Create `src/modules/auth/use_cases/login.py`:
```python
import bcrypt
from flask import abort
from src.core.auth import jwt_service


class LoginUseCase:
    def __init__(self, user_repository):
        self.user_repository = user_repository

    def execute(self, email, password):
        user = self.user_repository.find_by_email(email)
        if user is None or not bcrypt.checkpw(password.encode(), user.password_hash.encode()):
            abort(401, description="invalid credentials")
        return {"token": jwt_service.create_token(user.id)}
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/modules/auth/use_cases/test_login.py -v
```

Expected: 3 tests PASSED.

- [ ] **Step 5: Commit**

```bash
git add src/modules/auth/use_cases/login.py tests/modules/auth/use_cases/test_login.py
git commit -m "feat: add LoginUseCase"
```

---

### Task 8: AuthContainer, router, and route registration

**Files:**
- Create: `src/modules/auth/container.py`
- Create: `src/modules/auth/router.py`
- Modify: `src/core/extensions/routes.py`

- [ ] **Step 1: Create AuthContainer**

Create `src/modules/auth/container.py`:
```python
from dependency_injector import containers, providers
from src.modules.auth.infrastructure.user_repository import UserRepository
from src.modules.auth.serializers.user_serializer import UserSerializer
from src.modules.auth.use_cases.register import RegisterUseCase
from src.modules.auth.use_cases.login import LoginUseCase


class AuthContainer(containers.DeclarativeContainer):
    db = providers.Object(None)

    user_repository = providers.Factory(UserRepository, db=db)
    user_serializer = providers.Singleton(UserSerializer)

    register_use_case = providers.Factory(
        RegisterUseCase,
        user_repository=user_repository,
        user_serializer=user_serializer,
    )
    login_use_case = providers.Factory(
        LoginUseCase,
        user_repository=user_repository,
    )
```

- [ ] **Step 2: Create auth router**

Create `src/modules/auth/router.py`:
```python
from flask import Blueprint, jsonify, request, current_app
from dependency_injector import providers
from src.modules.auth.container import AuthContainer


def register_auth_routes(app):
    auth_bp = Blueprint("auth_bp", __name__)

    def get_container():
        container = AuthContainer()
        container.db.override(providers.Object(current_app.config["db"]))
        return container

    @auth_bp.route("/register", methods=["POST"])
    def register():
        data = request.get_json() or {}
        email = data.get("email")
        password = data.get("password")
        if not email or not password:
            return jsonify({"error": "email and password are required"}), 400
        result = get_container().register_use_case().execute(email, password)
        return jsonify(result), 201

    @auth_bp.route("/login", methods=["POST"])
    def login():
        data = request.get_json() or {}
        email = data.get("email")
        password = data.get("password")
        if not email or not password:
            return jsonify({"error": "email and password are required"}), 400
        result = get_container().login_use_case().execute(email, password)
        return jsonify(result), 200

    app.register_blueprint(auth_bp, url_prefix="/auth")
```

- [ ] **Step 3: Register auth routes in the app**

Modify `src/core/extensions/routes.py`:
```python
def register_routes(app):
    from src.modules.health.router import register_health_routes
    from src.modules.todo.router import register_todo_routes
    from src.modules.auth.router import register_auth_routes

    register_health_routes(app)
    register_todo_routes(app)
    register_auth_routes(app)

    return app
```

- [ ] **Step 4: Run existing tests to confirm nothing broken yet**

```bash
pytest tests/ -v
```

Expected: all existing tests PASS (todo routes are not protected yet).

- [ ] **Step 5: Commit**

```bash
git add src/modules/auth/container.py src/modules/auth/router.py src/core/extensions/routes.py
git commit -m "feat: add AuthContainer, auth router, and register /auth routes"
```

---

### Task 9: Update Todo entity

**Files:**
- Modify: `src/modules/todo/domain/todo.py`
- Modify: `tests/modules/todo/domain/test_todo.py`

- [ ] **Step 1: Update the domain test first**

Replace `tests/modules/todo/domain/test_todo.py`:
```python
from src.modules.todo.domain.todo import Todo


def test_todo_stores_all_fields():
    todo = Todo(title="Buy milk", description="From the store", status="pending", user_id=1, id=1)
    assert todo.id == 1
    assert todo.title == "Buy milk"
    assert todo.description == "From the store"
    assert todo.status == "pending"
    assert todo.user_id == 1


def test_todo_id_defaults_to_none():
    todo = Todo(title="Buy milk", description="From the store", status="pending", user_id=1)
    assert todo.id is None
```

- [ ] **Step 2: Run test to verify it fails**

```bash
pytest tests/modules/todo/domain/test_todo.py -v
```

Expected: `TypeError: __init__() got an unexpected keyword argument 'user_id'`

- [ ] **Step 3: Update the entity**

Replace `src/modules/todo/domain/todo.py`:
```python
class Todo:
    def __init__(self, title, description, status, user_id, id=None):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.user_id = user_id
```

- [ ] **Step 4: Run test to verify it passes**

```bash
pytest tests/modules/todo/domain/test_todo.py -v
```

Expected: 2 tests PASSED.

- [ ] **Step 5: Commit**

```bash
git add src/modules/todo/domain/todo.py tests/modules/todo/domain/test_todo.py
git commit -m "feat: add user_id field to Todo entity"
```

---

### Task 10: Update TodoRepository

**Files:**
- Modify: `src/modules/todo/infrastructure/todo_repository.py`
- Modify: `tests/modules/todo/infrastructure/test_todo_repository.py`

- [ ] **Step 1: Update the repository tests first**

Replace `tests/modules/todo/infrastructure/test_todo_repository.py`:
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
    todo = repo.create("Buy milk", "From the store", "pending", user_id=1)
    assert todo.id is not None
    assert todo.title == "Buy milk"
    assert todo.description == "From the store"
    assert todo.status == "pending"
    assert todo.user_id == 1


def test_list_returns_only_todos_for_user(repo):
    repo.create("T1", "D1", "pending", user_id=1)
    repo.create("T2", "D2", "done", user_id=2)
    result = repo.list(user_id=1)
    assert len(result) == 1
    assert result[0].title == "T1"


def test_list_returns_empty_when_no_todos_for_user(repo):
    repo.create("T1", "D1", "pending", user_id=2)
    assert repo.list(user_id=1) == []


def test_get_returns_todo_by_id_for_owner(repo):
    created = repo.create("T1", "D1", "pending", user_id=1)
    found = repo.get(created.id, user_id=1)
    assert found.title == "T1"
    assert found.id == created.id


def test_get_returns_none_for_wrong_owner(repo):
    created = repo.create("T1", "D1", "pending", user_id=1)
    assert repo.get(created.id, user_id=2) is None


def test_get_returns_none_for_missing_id(repo):
    assert repo.get(9999, user_id=1) is None


def test_update_changes_fields_for_owner(repo):
    created = repo.create("T1", "D1", "pending", user_id=1)
    updated = repo.update(created.id, user_id=1, data={"status": "done"})
    assert updated.status == "done"
    assert updated.title == "T1"


def test_update_returns_none_for_wrong_owner(repo):
    created = repo.create("T1", "D1", "pending", user_id=1)
    assert repo.update(created.id, user_id=2, data={"status": "done"}) is None


def test_update_returns_none_for_missing_id(repo):
    assert repo.update(9999, user_id=1, data={"status": "done"}) is None


def test_delete_removes_todo_for_owner(repo):
    created = repo.create("T1", "D1", "pending", user_id=1)
    result = repo.delete(created.id, user_id=1)
    assert result is True
    assert repo.get(created.id, user_id=1) is None


def test_delete_returns_false_for_wrong_owner(repo):
    created = repo.create("T1", "D1", "pending", user_id=1)
    assert repo.delete(created.id, user_id=2) is False


def test_delete_returns_false_for_missing_id(repo):
    assert repo.delete(9999, user_id=1) is False
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest tests/modules/todo/infrastructure/test_todo_repository.py -v
```

Expected: multiple failures — `TypeError` due to missing `user_id` argument.

- [ ] **Step 3: Update the repository**

Replace `src/modules/todo/infrastructure/todo_repository.py`:
```python
from tinydb import Query
from src.modules.todo.domain.todo import Todo


class TodoRepository:
    def __init__(self, db):
        self.table = db.table("todos")

    def list(self, user_id):
        TodoQuery = Query()
        return [self._to_entity(doc) for doc in self.table.search(TodoQuery.user_id == user_id)]

    def get(self, id, user_id):
        doc = self.table.get(doc_id=id)
        if doc is None or doc["user_id"] != user_id:
            return None
        return self._to_entity(doc)

    def create(self, title, description, status, user_id):
        doc_id = self.table.insert({
            "title": title,
            "description": description,
            "status": status,
            "user_id": user_id,
        })
        return Todo(id=doc_id, title=title, description=description, status=status, user_id=user_id)

    def update(self, id, user_id, data):
        doc = self.table.get(doc_id=id)
        if doc is None or doc["user_id"] != user_id:
            return None
        self.table.update(data, doc_ids=[id])
        return self.get(id, user_id)

    def delete(self, id, user_id):
        doc = self.table.get(doc_id=id)
        if doc is None or doc["user_id"] != user_id:
            return False
        self.table.remove(doc_ids=[id])
        return True

    def _to_entity(self, doc):
        return Todo(
            id=doc.doc_id,
            title=doc["title"],
            description=doc["description"],
            status=doc["status"],
            user_id=doc["user_id"],
        )
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/modules/todo/infrastructure/test_todo_repository.py -v
```

Expected: 12 tests PASSED.

- [ ] **Step 5: Commit**

```bash
git add src/modules/todo/infrastructure/todo_repository.py tests/modules/todo/infrastructure/test_todo_repository.py
git commit -m "feat: scope TodoRepository queries by user_id"
```

---

### Task 11: Update todo use cases

**Files:**
- Modify: `src/modules/todo/use_cases/create.py`
- Modify: `src/modules/todo/use_cases/list.py`
- Modify: `src/modules/todo/use_cases/get_by_id.py`
- Modify: `src/modules/todo/use_cases/update.py`
- Modify: `src/modules/todo/use_cases/delete.py`
- Modify: `tests/modules/todo/use_cases/test_create.py`
- Modify: `tests/modules/todo/use_cases/test_list.py`
- Modify: `tests/modules/todo/use_cases/test_get_by_id.py`
- Modify: `tests/modules/todo/use_cases/test_update.py`
- Modify: `tests/modules/todo/use_cases/test_delete.py`

- [ ] **Step 1: Update all use case tests**

Replace `tests/modules/todo/use_cases/test_create.py`:
```python
from unittest.mock import MagicMock
from src.modules.todo.use_cases.create import CreateTodoUseCase


def test_execute_creates_and_returns_serialized_todo():
    repo = MagicMock()
    serializer = MagicMock()
    todo = MagicMock()
    repo.create.return_value = todo
    serializer.serialize.return_value = {"id": 1, "title": "Buy milk", "status": "pending"}

    result = CreateTodoUseCase(repo, serializer).execute("Buy milk", "From the store", "pending", user_id=1)

    repo.create.assert_called_once_with("Buy milk", "From the store", "pending", 1)
    serializer.serialize.assert_called_once_with(todo)
    assert result == {"id": 1, "title": "Buy milk", "status": "pending"}
```

Replace `tests/modules/todo/use_cases/test_list.py`:
```python
from unittest.mock import MagicMock
from src.modules.todo.use_cases.list import ListTodoUseCase


def test_execute_returns_serialized_todos():
    repo = MagicMock()
    serializer = MagicMock()
    todos = [MagicMock(), MagicMock()]
    repo.list.return_value = todos
    serializer.serialize_many.return_value = [{"id": 1}, {"id": 2}]

    result = ListTodoUseCase(repo, serializer).execute(user_id=1)

    repo.list.assert_called_once_with(1)
    serializer.serialize_many.assert_called_once_with(todos)
    assert result == [{"id": 1}, {"id": 2}]


def test_execute_returns_empty_list_when_no_todos():
    repo = MagicMock()
    serializer = MagicMock()
    repo.list.return_value = []
    serializer.serialize_many.return_value = []

    result = ListTodoUseCase(repo, serializer).execute(user_id=1)

    assert result == []
```

Replace `tests/modules/todo/use_cases/test_get_by_id.py`:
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

    result = GetTodoByIdUseCase(repo, serializer).execute(1, user_id=1)

    repo.get.assert_called_once_with(1, 1)
    serializer.serialize.assert_called_once_with(todo)
    assert result == {"id": 1, "title": "Buy milk"}


def test_execute_raises_404_when_not_found():
    repo = MagicMock()
    serializer = MagicMock()
    repo.get.return_value = None

    with pytest.raises(NotFound):
        GetTodoByIdUseCase(repo, serializer).execute(999, user_id=1)
```

Replace `tests/modules/todo/use_cases/test_update.py`:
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

    result = UpdateTodoUseCase(repo, serializer).execute(1, user_id=1, data={"status": "done"})

    repo.update.assert_called_once_with(1, 1, {"status": "done"})
    serializer.serialize.assert_called_once_with(todo)
    assert result == {"id": 1, "status": "done"}


def test_execute_raises_404_when_not_found():
    repo = MagicMock()
    serializer = MagicMock()
    repo.update.return_value = None

    with pytest.raises(NotFound):
        UpdateTodoUseCase(repo, serializer).execute(999, user_id=1, data={"status": "done"})
```

Replace `tests/modules/todo/use_cases/test_delete.py`:
```python
import pytest
from unittest.mock import MagicMock
from werkzeug.exceptions import NotFound
from src.modules.todo.use_cases.delete import DeleteTodoUseCase


def test_execute_deletes_todo():
    repo = MagicMock()
    repo.delete.return_value = True

    DeleteTodoUseCase(repo).execute(1, user_id=1)

    repo.delete.assert_called_once_with(1, 1)


def test_execute_raises_404_when_not_found():
    repo = MagicMock()
    repo.delete.return_value = False

    with pytest.raises(NotFound):
        DeleteTodoUseCase(repo).execute(999, user_id=1)
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest tests/modules/todo/use_cases/ -v
```

Expected: failures due to wrong call signatures.

- [ ] **Step 3: Update all use case implementations**

Replace `src/modules/todo/use_cases/create.py`:
```python
class CreateTodoUseCase:
    def __init__(self, todo_repository, todo_serializer):
        self.todo_repository = todo_repository
        self.todo_serializer = todo_serializer

    def execute(self, title, description, status, user_id):
        todo = self.todo_repository.create(title, description, status, user_id)
        return self.todo_serializer.serialize(todo)
```

Replace `src/modules/todo/use_cases/list.py`:
```python
class ListTodoUseCase:
    def __init__(self, todo_repository, todo_serializer):
        self.todo_repository = todo_repository
        self.todo_serializer = todo_serializer

    def execute(self, user_id):
        todos = self.todo_repository.list(user_id)
        return self.todo_serializer.serialize_many(todos)
```

Replace `src/modules/todo/use_cases/get_by_id.py`:
```python
from flask import abort


class GetTodoByIdUseCase:
    def __init__(self, todo_repository, todo_serializer):
        self.todo_repository = todo_repository
        self.todo_serializer = todo_serializer

    def execute(self, id, user_id):
        todo = self.todo_repository.get(id, user_id)
        if todo is None:
            abort(404)
        return self.todo_serializer.serialize(todo)
```

Replace `src/modules/todo/use_cases/update.py`:
```python
from flask import abort


class UpdateTodoUseCase:
    def __init__(self, todo_repository, todo_serializer):
        self.todo_repository = todo_repository
        self.todo_serializer = todo_serializer

    def execute(self, id, user_id, data):
        todo = self.todo_repository.update(id, user_id, data)
        if todo is None:
            abort(404)
        return self.todo_serializer.serialize(todo)
```

Replace `src/modules/todo/use_cases/delete.py`:
```python
from flask import abort


class DeleteTodoUseCase:
    def __init__(self, todo_repository):
        self.todo_repository = todo_repository

    def execute(self, id, user_id):
        deleted = self.todo_repository.delete(id, user_id)
        if not deleted:
            abort(404)
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/modules/todo/use_cases/ -v
```

Expected: 10 tests PASSED.

- [ ] **Step 5: Commit**

```bash
git add src/modules/todo/use_cases/ tests/modules/todo/use_cases/
git commit -m "feat: pass user_id through all todo use cases"
```

---

### Task 12: Update todo router

**Files:**
- Modify: `src/modules/todo/router.py`

- [ ] **Step 1: Replace the router**

Replace `src/modules/todo/router.py`:
```python
from flask import Blueprint, jsonify, request, current_app, g
from dependency_injector import providers
from src.modules.todo.container import TodoContainer
from src.core.auth.jwt_guard import require_auth


def register_todo_routes(app):
    todo_bp = Blueprint("todo_bp", __name__)

    def get_container():
        container = TodoContainer()
        container.db.override(providers.Object(current_app.config["db"]))
        return container

    @todo_bp.route("/", methods=["POST"])
    @require_auth
    def create_todo():
        data = request.get_json() or {}
        title = data.get("title")
        description = data.get("description")
        status = data.get("status", "pending")
        if not title or not description:
            return jsonify({"error": "title and description are required"}), 400
        if status not in ("pending", "in_progress", "done"):
            return jsonify({"error": "status must be pending, in_progress, or done"}), 400
        result = get_container().create_todo_use_case().execute(title, description, status, g.user_id)
        return jsonify(result), 201

    @todo_bp.route("/", methods=["GET"])
    @require_auth
    def list_todos():
        result = get_container().list_todo_use_case().execute(g.user_id)
        return jsonify(result), 200

    @todo_bp.route("/<int:id>", methods=["GET"])
    @require_auth
    def get_todo(id):
        result = get_container().get_todo_by_id_use_case().execute(id, g.user_id)
        return jsonify(result), 200

    @todo_bp.route("/<int:id>", methods=["PUT"])
    @require_auth
    def update_todo(id):
        data = request.get_json() or {}
        allowed = {"title", "description", "status"}
        update_data = {k: v for k, v in data.items() if k in allowed}
        if "status" in update_data and update_data["status"] not in ("pending", "in_progress", "done"):
            return jsonify({"error": "status must be pending, in_progress, or done"}), 400
        result = get_container().update_todo_use_case().execute(id, g.user_id, update_data)
        return jsonify(result), 200

    @todo_bp.route("/<int:id>", methods=["DELETE"])
    @require_auth
    def delete_todo(id):
        get_container().delete_todo_use_case().execute(id, g.user_id)
        return "", 204

    app.register_blueprint(todo_bp, url_prefix="/todos")
```

- [ ] **Step 2: Run the full test suite to see the current state**

```bash
pytest tests/ -v
```

Expected: unit tests PASS; integration tests in `tests/test_api.py` FAIL with 401 (todos now require auth).

- [ ] **Step 3: Commit**

```bash
git add src/modules/todo/router.py
git commit -m "feat: protect all todo routes with @require_auth"
```

---

### Task 13: Update integration tests

**Files:**
- Modify: `tests/test_api.py`

- [ ] **Step 1: Replace the integration tests**

The `app` and `client` fixtures already live in `tests/conftest.py` — do not redefine them.

Replace `tests/test_api.py`:
```python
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
```

- [ ] **Step 2: Run all tests**

```bash
pytest tests/ -v
```

Expected: all tests PASS.

- [ ] **Step 3: Commit**

```bash
git add tests/test_api.py
git commit -m "test: update integration tests for auth and per-user todo isolation"
```
