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
