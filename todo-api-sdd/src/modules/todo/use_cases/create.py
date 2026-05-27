class CreateTodoUseCase:
    def __init__(self, todo_repository, todo_serializer):
        self.todo_repository = todo_repository
        self.todo_serializer = todo_serializer

    def execute(self, title, description, status, user_id):
        todo = self.todo_repository.create(title, description, status, user_id)
        return self.todo_serializer.serialize(todo)
