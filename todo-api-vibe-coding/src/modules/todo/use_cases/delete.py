from flask import abort


class DeleteTodoUseCase:
    def __init__(self, todo_repository):
        self.todo_repository = todo_repository

    def execute(self, id, user_id):
        deleted = self.todo_repository.delete(id, user_id)
        if not deleted:
            abort(404)
