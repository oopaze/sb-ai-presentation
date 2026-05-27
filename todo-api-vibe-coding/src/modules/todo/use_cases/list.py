class ListTodoUseCase:
    def __init__(self, todo_repository, todo_serializer):
        self.todo_repository = todo_repository
        self.todo_serializer = todo_serializer

    def execute(self, user_id):
        todos = self.todo_repository.list(user_id)
        return self.todo_serializer.serialize_many(todos)
