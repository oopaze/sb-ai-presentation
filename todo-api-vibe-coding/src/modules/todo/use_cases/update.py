from flask import abort


class UpdateTodoUseCase:
    def __init__(self, todo_repository, todo_serializer):
        self.todo_repository = todo_repository
        self.todo_serializer = todo_serializer

    def execute(self, id, data, user_id):
        todo = self.todo_repository.update(id, data, user_id)
        if todo is None:
            abort(404)
        return self.todo_serializer.serialize(todo)
