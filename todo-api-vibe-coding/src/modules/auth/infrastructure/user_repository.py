from tinydb import Query

from src.modules.auth.domain.user import User


class UserRepository:
    def __init__(self, db):
        self.table = db.table("users")

    def find_by_username(self, username):
        doc = self.table.get(Query().username == username)
        return self._to_entity(doc) if doc else None

    def create(self, username, password_hash):
        doc_id = self.table.insert({"username": username, "password_hash": password_hash})
        return User(id=doc_id, username=username, password_hash=password_hash)

    def _to_entity(self, doc):
        return User(id=doc.doc_id, username=doc["username"], password_hash=doc["password_hash"])
