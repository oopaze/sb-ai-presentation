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
