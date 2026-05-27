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
