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
