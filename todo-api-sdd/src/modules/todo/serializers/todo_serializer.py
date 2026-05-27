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
